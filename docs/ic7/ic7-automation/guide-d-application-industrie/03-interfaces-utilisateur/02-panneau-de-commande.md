# 3.2 Panneau de commande

## 3.2.1 Options de panneau de commande iC7

La série iC7 offre un large éventail d’interfaces correspondant à différentes exigences de connectivité pour prendre en charge les réglementations sans fil.

La série iC7 offre les deux options de panneau de commande suivantes. Reportez-vous au manuel de configuration correspondant pour plus d’informations sur les panneaux de commande disponibles pour votre produit.

![](../_img/p0035-10.png){width=682px}

**Illustration 3: Options de panneau de commande**

- **Blind Panel OPX00** : Le panneau affiche l’état de base des indicateurs du variateur et du bus de terrain. Le panneau est généralement utilisé lorsqu’une intervention limitée sur le variateur est nécessaire après l’installation et la mise en service, ou lorsque les variateurs sont contrôlés par bus de terrain.

- **Control Panel 2.8 OPX20** : Le panneau constitue l’interface utilisateur standard et il est utilisé lorsqu’une interaction fréquente avec le variateur est nécessaire. Ce panneau permet de configurer facilement le variateur à l’aide de paramètres et de surveiller son état. Il affiche également les notifications d’événements.

Le panneau de commande 2.8 0PX20 présente les caractéristiques suivantes :

- Interface utilisateur monochrome 2,8" avec une résolution d’affichage de 240 x 160 pixels.

- LED illustrant l’état du variateur et la communication du bus de terrain.

- Indicateur Halo en 3 couleurs permettant de connaître l’état du variateur d’un simple coup d’œil.

- Un écran qui peut être personnalisé pour afficher les informations requises ou essentielles.

- Boutons permettant de commander le variateur localement, y compris un à bascule pour alterner facilement entre la commande locale et la commande à distance.

<span id="page-36"></span>

- Widgets de paramètres prenant en charge des caractères alphanumériques et spéciaux, des nombres entiers, des virgules flottantes, des formats de date et d’heure, des listes de sélection et des ordres de configuration des données d’application.

- Textes d’aide pour faciliter la commande.

## 3.2.2 Éléments du panneau de commande

Le panneau de commande propose une interface qui permet de configurer et de commander facilement le convertisseur. Cette section décrit les éléments de toutes les options du panneau de commande.

![](../_img/p0036-06.png){width=683px}

**Illustration 4: Éléments du panneau de commande**

Le tableau suivant décrit les éléments du panneau de commande :

**Tableau 8: Description des éléments du panneau de commande**

|**Légende**|**Nom de l’élément**|**Description**|
|---|---|---|
|1|Indicateurs du bus de<br>terrain|Les LED indiquent l’état des interfaces de communication X1 et X2.<br>l<br>**[ST]**<br><br>Une LED verte clignotante indique que les interfaces de communication sont en état<br>d’exploitation normal.<br><br>La LED rouge clignotante indique qu’une erreur s’est produite et que la communication<br>est impossible.|
|||l<br>**[X1]**<br><br>La LED verte clignotante indique un échange de données sur l’interface de<br>communication X1.|
|||<br>La LED rouge clignotante indique une erreur lors de l’échange de données sur l’interface<br>de communication X1.|
|||l<br>**[X2]**<br><br>La LED verte clignotante indique un échange de données sur l’interface de<br>communication X2.<br><br>La LED rouge clignotante indique une erreur lors de l’échange de données sur l’interface<br>de communication X2.|
|2|Écran|Permet d’accéder au contenu et aux réglages. L’écran fournit des informations détaillées sur l’état<br>du convertisseur.|

<span id="page-37"></span>

**Tableau 8: Description des éléments du panneau de commande - (suite)**

|**Légende**|**Nom de l’élément**|**Description**|
|---|---|---|
|3|Indicateurs d’état du<br>convertisseur|Les LED indiquent l’état du convertisseur.<br>l<br>**[WARN]**<br><br>Lorsque ce texte est allumé en jaune, il indique un événement de niveau avertissement.<br>l<br>**[READY]**<br><br>Lorsque ce texte est allumé en blanc, cela indique que le convertisseur est prêt à<br>fonctionner.<br><br>Lorsque ce texte clignote en blanc (1 Hz), cela indique que le convertisseur est sous<br>tension mais n’est pas prêt.<br>l<br>**[FAULT]**<br><br>Lorsque ce texte s’allume en rouge, il indique un défaut.<br>L’état du convertisseur est également indiqué par le Halo, dont les indicateurs de couleur sont les<br>mêmes que les textes d’état du convertisseur sur le panneau de commande.|
|4|Bouton retour|Permet de naviguer vers l’écran affiché précédemment ou vers un niveau de menu supérieur au<br>menu actuel.|
|5|REM/LOC|Permet d’alterner le mode de fonctionnement du convertisseur entre distant et local.|
|6|Bouton Run|Lance le fonctionnement du convertisseur.|
|7|LED RUN|Le voyant présente les états suivants :<br>l<br>**On**: La commande de démarrage est appliquée et le convertisseur est en modulation.<br>l<br>**Off**: Le convertisseur s’est arrêté et la commande de démarrage n’est pas appliquée.|
|8|LED OFF|Le voyant présente les états suivants :<br>l<br>**Allumé en continu**: L’indicateur est dans cet état pour l’une des deux raisons suivantes :<br><br>Le convertisseur n’est pas en modulation et fonctionne en roue libre.<br><br>Le signal d’arrêt est appliqué, la sortie est active et le convertisseur suit la rampe de<br>décélération jusqu’à ce qu’il soit en roue libre ou qu’il redémarre. Les temps de rampe, les<br>protections et les fonctions d’arrêt prolongent cet état.<br>l<br>**Clignote pendant 3 secondes**: Indique que la commande de démarrage est lancée, mais que<br>le convertisseur ne parvient pas à démarrer.<br>l<br>**Off**: Le convertisseur fonctionne, un signal de démarrage est appliqué, et la sortie est active.<br>Cela inclut également la rampe, le fonctionnement sur référence et l’AMA.<br>**Remarque**: Lorsqu’un défaut se produit sur le convertisseur, la LED est allumée même si la com-<br>mande de démarrage est disponible. En cas d’événement de type défaut, si la commande de dé-<br>marrage est désactivée et réactivée, la LED Off clignote.|
|9|Bouton Stop|Arrête le fonctionnement du convertisseur.|
|10|Bouton Info|Fournit des informations plus détaillées sur un événement survenu dans le convertisseur. La<br>touche Info affiche également une aide contextuelle pour les paramètres.|
|11|Boutons fléchés et<br>bouton OK|l<br>**Boutons fléchés**: Permettent de naviguer entre les différents écrans et menus.<br>l<br>**[OK]**: Principalement utilisé pour confirmer les sélections et les données sur l’écran du<br>panneau de commande.|
|12|Bouton Home/Menu|Permet de basculer entre l’écran d’accueil et le menu du paramètre en cours afin de permettre un<br>accès rapide aux informations d’état clés pendant la configuration des paramètres.|

## 3.2.3 Configurations de base du panneau de commande

Voici quelques configurations de base du panneau de commande :

l Affichage de l’état du moteur et du variateur, notamment avertissements et défauts.

<span id="page-38"></span>

- Menus de navigation, permettant de consulter et de modifier les réglages des paramètres du variateur.

## 3.2.4 Démarrage du variateur et écran du panneau de commande

Pendant la mise sous tension du variateur, l’écran du panneau de commande affiche le logo iC7 jusqu’à ce qu’il soit prêt à fonctionner.

**REMARQUE**

Au démarrage du variateur, il faut compter 25 à 30 secondes avant qu’il ne soit prêt et que l’écran du panneau de commande passe à l’écran d’état (par défaut).

## 3.2.5 Explication des écrans d’état

Lorsque le variateur est prêt, l’écran du panneau de commande affiche l’écran _d’état_ . L’écran _d’état_ peut être personnalisé.

![](../_img/p0038-09.png){width=683px}

**Illustration 5: Écran d’état (vue en donut/vue en liste)**

- **1** Le nom du variateur, qui peut être modifié à l’aide du **2** L’état du variateur (voir le tableau suivant). paramètre 8.7.1 Nom de l’actif. Affiche le nom du logiciel d’application par défaut.

- **3** La commande actuelle du variateur. REM indique la commande à distance et LOC indique la commande locale. La flèche indique le sens du moteur.

   - **4** La valeur sélectionnée avec le paramètre 8.3.2.2 Ligne d’état droite.

- **5** La valeur du signal d’état sous forme de vue infographique **6** en donut. Un seul signal peut être affiché dans une vue en donut. En cas de configuration de plusieurs signaux, l’écran passe à une vue en liste. La vue en liste présente un minimum de deux et un maximum de cinq signaux.

- Un avertissement apparaît en bas de l’écran lorsqu’il se produit et disparaît automatiquement lorsque la condition de déclenchement a été supprimée.

Pour naviguer entre les écrans d’état _Écran d’état 1_ et _Écran d’état 2_ , utilisez les flèches gauche et droite sur le panneau de commande.

La ligne d’état du panneau de commande indique l’état du variateur. Les textes des lignes d’état sont générés dynamiquement, en fonction de la configuration du système. Voici quelques exemples de fonctionnement de base :

**Tableau 9: Textes d’état du variateur**

|**État du variateur sur le panneau**|**Description**|
|---|---|
|Variateur prêt|Le variateur est sous tension et prêt à démarrer.|
|Fonctionnement sur référence|Le variateur fonctionne à la référence sélectionnée.|
|Fonctionnement à l’arrêt|Le variateur fonctionne avec la référence 0.|
|En cours d’arrêt|Le variateur se prépare à s’arrêter.|
|Arrêté|Le variateur est arrêté suite à une commande d’arrêt active.|
|En roue libre|Le variateur tourne en roue libre suite à une commande de roue libre active.|
|Arrêt rapide|Le variateur s’arrête suite à une commande d’arrêt rapide active.|

<span id="page-39"></span>

**Tableau 9: Textes d’état du variateur - (suite)**

|**État du variateur sur le panneau**|**Description**|
|---|---|
|Interverrouillage de démarrage|Le variateur est arrêté alors qu’une commande de démarrage est active. Pour redémarrer<br>après le retrait du blocage, la commande de démarrage doit être supprimée et relancée.|
|Démarrage bloqué|Le variateur est dans un état empêchant le démarrage. Toutes les commandes de démar-<br>rage sont ignorées.|
|Référence désactivée|La consigne du variateur a été désactivée avec le mot de contrôle PROFIdrive (voir 2.12.2<br>Mot de contrôle<br>).|
|Inversion|Le variateur est en inversion suite à une commande d’inversion active.|
|Inversion sur référence|Le variateur est en inversion à la référence sélectionnée.|
|Moteur déconnecté|Le variateur a détecté un moteur déconnecté (voir le paramètre4.5.3 Réponse moteur<br>déconnectédans 6.5.5<br>Protection (indice de menu 4.5)<br>).|
|Défaut !|Le variateur a détecté un défaut. La condition de défaut n’est plus présente et le défaut<br>peut être réinitialisé.|
|Défaut actif !|Le variateur a détecté un défaut actif. Le défaut ne peut pas être réinitialisé tant que la<br>condition du défaut reste présente.|
|Défaut bloquant !|Le variateur a détecté un défaut nécessitant une intervention humaine. La réinitialisation<br>du défaut nécessite un cycle de puissance avant que le variateur ne puisse être à nou-<br>veau opérationnel.|
|Défaut ! En cours d’arrêt|Le variateur a détecté un défaut et va s’arrêter.|
|Défaut ! Déclassement|Le variateur déclasse sa sortie pour assurer la protection thermique du filtre harmonique<br>avancé (voir le paramètre3.4.3 Réponse commutateur thermiquedans6.4.5<br>Filtre harmo-<br>nique avancé (indice de menu 3.4)<br>).|
|Safe Torque Off (STO)|Le variateur tourne en roue libre suite à une commande STO active.|
|Arrêt de sécurité (SS1/SS2)|Le variateur s’arrête sur un ordre d’arrêt de sécurité.|
|Marche par à-coups|Le variateur fonctionne en mode marche par à-coups ou jogging.|
|Marche par à-coups à l’arrêt|Le variateur fonctionne en mode marche par à-coups avec la référence 0.|
|Marche par à-coups sur référence|Le variateur fonctionne en mode par à-coups avec la référence correspondante sélection-<br>née.|
|Fonctionnement sur référence gelée|Le variateur fonctionne en mode référence gelée suite à un ordre de référence gelée actif.|
|Arrêt de la référence gelée en cours|Le variateur se met en mode arrêt suite à une commande d’arrêt active avec un ordre de<br>référence gelée.|
|Fonctionnement/En cours d’arrêt/Marche<br>par à-coups avec :|Le variateur est en marche, en cours d’arrêt ou en marche par à-coups et a dépassé la li-<br>mite indiquée. Par exemple,_Fonctionnement – Limite de puissance_.|
|l<br>Limite de puissance<br>l<br>Limite de sous-tension<br>l<br>Limite de surtension<br>l<br>Limite de couple<br>l<br>Limite de courant<br>l<br>Vitesse limite|Certaines limites possibles sont indiquées dans la cellule de gauche.|
|AMA prêt|L’adaptation avancée au moteur est activée et attend la commande de démarrage.|
|AMA en cours|L’adaptation avancée au moteur fonctionne, mesurant les données du moteur.|

![](../_img/p0039-04.png){width=702px}

<span id="page-40"></span>

**Tableau 9: Textes d’état du variateur - (suite)**

|**État du variateur sur le panneau**|**Description**|
|---|---|
|AMA terminée|L’adaptation avancée au moteur est terminée. Pour redémarrer le variateur, retirez-le, puis<br>relancez la commande de démarrage.|
|Est. inertie prêt|L’estimation d’inertie est activée et attend la commande de démarrage.|
|Est. de l’inertie en cours|L’estimation d’inertie est en train de mesurer l’inertie du système.|
|Est. de l’inertie terminée|L’estimation de l’inertie est terminée. Pour redémarrer le variateur, retirez-le et relancez la<br>commande de démarrage.|
|Mode sauvegarde 24 V|Le variateur est alimenté par l’alimentation de secours 24 V. Le module de puissance du<br>variateur est désactivé.|
|Test de retour du moteur prêt|Le test de retour du moteur est activé et attend la commande de démarrage.|
|Test de retour du moteur en cours|Test de retour du moteur en cours, vérification des réglages de retour.|
|Réglage automatique en cours|Le réglage automatique du contrôleur de process est en cours, mesure les caractéris-<br>tiques de l’installation.|

## 3.2.6 Ajustage du rétroéclairage et du contraste de l’écran

Sur l’écran _Status Screen 1_ ou _Status Screen 2_ , il est possible d’ajuster l’intensité du rétroéclairage et le contraste de l’écran.

Pour ajuster les réglages de rétroéclairage et de contraste de l’écran, appuyez sur le bouton [Info] et sur l’un des boutons fléchés du panneau de commande. Les réglages sont affichés sur l’écran :

![](../_img/p0040-07.png){width=683px}

**Illustration 6: Modification de l’intensité du rétroéclairage et du contraste**

- Pour modifier l’intensité du rétroéclairage, continuez à appuyer sur le bouton [Info] ainsi que sur les boutons fléchés haut et bas du panneau de commande.

- Pour modifier le contraste, continuez d’appuyer sur le bouton [Info] avec les touches fléchées gauche et droite du panneau de commande.

## 3.2.7 Modification du contenu des écrans d’état

Le contenu des écrans d’état peut être modifié avec les paramètres des groupes de paramètres 8.3.3 Écran d’état 1 et 8.3.4 Écran d’état 2. Il est possible de sélectionner jusqu’à cinq signaux d’état pour chaque écran. Par défaut, _Écran d’état 1_ affiche la valeur réelle du mode de commande sélectionné, par exemple la vitesse, et _Écran d’état 2_ affiche trois signaux :

- Vitesse de l’arbre moteur

- Couple moteur

- Puissance de l'arbre moteur

Si l’écran affiche un seul signal, il s’affiche sur un graphique circulaire. Si l’écran affiche plus d’un signal, ils sont affichés sur une ligne.

## 3.2.8 Menu principal et navigation globale

Le bouton [Home/Menu] permet basculer entre les écrans d’état et l’écran de menu principal.

<span id="page-41"></span>

![](../_img/p0041-02.png){width=682px}

**Illustration 7: Écran du menu principal**

#### Techniques de navigation de base

Utiliser les boutons de navigation du panneau de commande pour naviguer entre les menus principaux et à l’intérieur de ces derniers.

- Pour accéder aux différentes entrées du menu, appuyez sur les flèches haut ou bas du panneau de commande.

- Pour accéder à un niveau inférieur dans le menu, appuyez sur le bouton _OK_ , et pour accéder à un niveau supérieur, appuyez sur le bouton _Back_ .

#### Contenu du menu

Le menu principal comporte 4 sélections

**Tableau 10: Contenu du menu principal**

![](../_img/p0041-11.png){width=704px}

*Illustration 8: Écran Événements*

<span id="page-42"></span>

**Tableau 10: Contenu du menu principal - (suite)**

![](../_img/p0042-03.png){width=705px}

## 3.2.9 Modification des sélections dans un paramètre

Lorsqu’un paramètre comporte des sélections, son indice et son nom sont signalés en noir. Le paramètre exemple de cette procédure est P 5.8.6.2.1 Ramp 1 Type.

![](../_img/p0042-06.png){width=683px}

*Illustration 9: Paramètre avec sélections*

**1.** Appuyez sur le bouton [Home/Menu] pour accéder au menu principal.

**2.** Accédez à _Setup & Service_ et appuyez sur [OK].

**3.** Accédez à _Tous les paramètres_ et appuyez sur [OK].

**4.** Pour afficher les sélections d’un paramètre, naviguez jusqu’au paramètre dans la structure des paramètres et appuyez sur [OK] sur le panneau de commande. Les sélections disponibles pour le paramètre sont affichées sur l’écran.

<span id="page-43"></span>

![](../_img/p0043-02.png){width=638px}

**Illustration 10: Les sélections d’un paramètre**

**5.** Pour parcourir les sélections, appuyez sur les boutons fléchés haut ou bas.

**6.** Pour effectuer une sélectionner, appuyez sur [OK].

## 3.2.10 Modification d'une valeur de paramètre

L’exemple de paramètre de cette procédure est P 5.8.6.2.2 Ramp 1 Accel. .

**1.** Appuyez sur le bouton [Home/Menu] pour accéder au menu principal.

**2.** Accédez à _Setup & Service_ et appuyez sur [OK].

**3.** Accédez à _Tous les paramètres_ et appuyez sur [OK].

**4.** Accédez au paramètre 5.8.6.2.2 Ramp 1 Accel. Time et appuyez sur [OK].

La plage du paramètre (valeurs minimale à maximale) est indiquée en bas de l’écran du panneau de commande.

**5.** Pour accéder aux valeurs avant ou après les décimales, utilisez les boutons fléchés gauche et droit. Le chiffre est surligné en noir pour indiquer l’emplacement où le curseur est actif.

**6.** Pour augmenter ou diminuer la valeur, appuyez sur les boutons fléchés haut et bas.

**7.** Confirmez les modifications en appuyant sur [OK].

L’illustration suivante représente le processus de modification de la valeur d’un paramètre.

![](../_img/p0043-17.png){width=638px}

**Illustration 11: Modification de la valeur d'un paramètre**

## 3.2.11 Verrouillage de l’écran du panneau de commande

Pour éviter toute interaction involontaire via le panneau de commande, l’écran du panneau de commande peut être verrouillé.

Pour verrouiller le panneau de commande, appuyez sur le bouton [Back] pendant 3 secondes. Au bout de 3 secondes, l’écran suivant apparaît.

![](../_img/p0043-22.png){width=682px}

**Illustration 12: Écran de verrouillage du panneau de commande**

Lorsque le panneau de commande est verrouillé, les boutons ne fonctionnent pas.

<span id="page-44"></span>

Pour déverrouiller le panneau de commande, appuyez sur le bouton [Back] pendant 3 secondes.

## 3.2.12 Raccourcis du panneau de commande

Le tableau ci-après énumère les raccourcis permettant de naviguer dans le panneau de commande.

**Tableau 11: Raccourcis du panneau de commande**

|**Action**|**Conditions préalables**|**Boutons**|**Temps d’activation**|
|---|---|---|---|
|Défilement rapide|Dans un menu ou une liste de<br>choix|Flèches haut et bas|1 s pour s’activer|
|Réinitialiser aux réglages<br>d’usine||_Home_+_Retour_+ flèche bas|3 s pour s’activer|
|Verrouillage du clavier||Back|3 s pour s’activer ou se désacti-<br>ver|
|Modification du point de<br>consigne de référence|l<br>L’écran d’_Accueil_est actif<br>l<br>Le mode LOC est actif<br>l<br>Contrôle autorisé|_[OK]_|Une seule pression|
|Réglage du contraste et de la lu-<br>minosité de l’écran|L’écran d’_Accueil_est actif|_Info_+ flèches|Pression simultanée en continu|
|Modifier la langue utilisée dans<br>le panneau de commande|L’écran d’_Accueil_est actif|_Info_+_Back_|Une seule pression|

## 3.2.13 Sauvegarde et restauration

- 3.2.13.1 **Réalisation d’une sauvegarde du système à l’aide du panneau de commande**

Sauvegarder la configuration système actuelle à l’aide du panneau de commande

**1.** Appuyez sur le bouton [Home/Menu] pour accéder au menu principal.

**2.** Accédez à _Configuration et entretien_ > _Sauvegarde et restauration_ .

**3.** Sélectionnez _Sauvegarde_ .

![](../_img/p0044-13.png){width=639px}

![](../_img/p0044-14.png){width=228px}

*Illustration 13: Menu Sauvegarde et restauration*

L’assistant de sauvegarde démarre.

<span id="page-45"></span>

![](../_img/p0045-02.png){width=638px}

**Illustration 14: Démarrage de la sauvegarde**

**4.** Appuyez sur [Flèche droite] pour démarrer le processus de sauvegarde.

**5.** Sélectionnez l’emplacement de stockage du fichier de sauvegarde.

Les destinations de sauvegarde disponibles dépendent de la configuration du matériel.

![](../_img/p0045-07.png){width=638px}

**Illustration 15: Sélectionnez l’emplacement de sauvegarde**

**REMARQUE :** Les sélections dépendent de la configuration du matériel.

**6.** Appuyez sur [Flèche droite] et attendez que l’opération soit terminée.

![](../_img/p0045-11.png){width=638px}

**Illustration 16: Sauvegarde terminée**

**7.** Pour quitter, appuyez sur [OK].

### 3.2.13.2 Restauration de la configuration système à l’aide du panneau de commande

Restauration de la configuration système à partir d’un fichier de sauvegarde ou des réglages d’usine par défaut à l’aide du panneau de commande

**1.** Appuyez sur le bouton [Home/Menu] pour accéder au menu principal.

**2.** Accédez à _Configuration et entretien_ > _Sauvegarde et restauration_ .

**3.** Sélectionnez _Restaurer_ .

<span id="page-46"></span>

![](../_img/p0046-02.png){width=639px}

**Illustration 17: Menu Sauvegarde et restauration**

L’assistant de sauvegarde démarre.

![](../_img/p0046-05.png){width=639px}

**Illustration 18: Démarrage de la restauration**

**4.** Appuyez sur [Flèche droite] pour lancer le processus de restauration.

**5.** Vous avez le choix entre restaurer la configuration système à partir d’un fichier de sauvegarde ou rétablir les réglages d’usine par défaut.

![](../_img/p0046-09.png){width=228px}

**Illustration 19: Sélection du type de restauration**

   - Sélectionnez _Restaurer à partir de la sauvegarde_ , puis sélectionnez le fichier à restaurer.

   - Sélectionnez _Restaurer les réglages d’usine_

**6.** Appuyez sur [OK] pour confirmer le remplacement des réglages actuels et attendre que l’opération se termine.

![](../_img/p0046-15.png){width=639px}

**Illustration 20: Confirmation de l’opération de restauration**

<span id="page-47"></span>

![](../_img/p0047-02.png){width=638px}

**Illustration 21: Sauvegarde terminée**

**7.** Pour quitter, appuyez sur [OK].
