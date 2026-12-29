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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Légende</strong></th><th><strong>Nom de l’élément</strong></th><th><strong>Description</strong></th></tr>
<tr><td>1</td><td>Indicateurs du bus de terrain</td><td>Les LED indiquent l’état des interfaces de communication X1 et X2.<br>• <strong>[ST]</strong><br>• Une LED verte clignotante indique que les interfaces de communication sont en état d’exploitation normal.<br>• La LED rouge clignotante indique qu’une erreur s’est produite et que la communication est impossible.<br>• <strong>[X1]</strong><br>• La LED verte clignotante indique un échange de données sur l’interface de communication X1.<br>• La LED rouge clignotante indique une erreur lors de l’échange de données sur l’interface de communication X1.<br>• <strong>[X2]</strong><br>• La LED verte clignotante indique un échange de données sur l’interface de communication X2.<br>• La LED rouge clignotante indique une erreur lors de l’échange de données sur l’interface de communication X2.</td></tr>
<tr><td>2</td><td>Écran</td><td>Permet d’accéder au contenu et aux réglages. L’écran fournit des informations détaillées sur l’état du convertisseur.</td></tr>
</table>
</div>

<span id="page-37"></span>

**Tableau 8: Description des éléments du panneau de commande - (suite)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Légende</strong></th><th><strong>Nom de l’élément</strong></th><th><strong>Description</strong></th></tr>
<tr><td>3</td><td>Indicateurs d’état du convertisseur</td><td>Les LED indiquent l’état du convertisseur.<br>• <strong>[WARN]</strong><br>• Lorsque ce texte est allumé en jaune, il indique un événement de niveau avertissement.<br>• <strong>[READY]</strong><br>• Lorsque ce texte est allumé en blanc, cela indique que le convertisseur est prêt à fonctionner.<br>• Lorsque ce texte clignote en blanc (1 Hz), cela indique que le convertisseur est sous tension mais n’est pas prêt.<br>• <strong>[FAULT]</strong><br>• Lorsque ce texte s’allume en rouge, il indique un défaut.<br>L’état du convertisseur est également indiqué par le Halo, dont les indicateurs de couleur sont les mêmes que les textes d’état du convertisseur sur le panneau de commande.</td></tr>
<tr><td>4</td><td>Bouton retour</td><td>Permet de naviguer vers l’écran affiché précédemment ou vers un niveau de menu supérieur au menu actuel.</td></tr>
<tr><td>5</td><td>REM/LOC</td><td>Permet d’alterner le mode de fonctionnement du convertisseur entre distant et local.</td></tr>
<tr><td>6</td><td>Bouton Run</td><td>Lance le fonctionnement du convertisseur.</td></tr>
<tr><td>7</td><td>LED RUN</td><td>Le voyant présente les états suivants :<br>• <strong>On</strong> : La commande de démarrage est appliquée et le convertisseur est en modulation.<br>• <strong>Off</strong> : Le convertisseur s’est arrêté et la commande de démarrage n’est pas appliquée.</td></tr>
<tr><td>8</td><td>LED OFF</td><td>Le voyant présente les états suivants :<br>• <strong>Allumé en continu</strong> : L’indicateur est dans cet état pour l’une des deux raisons suivantes :<br>• Le convertisseur n’est pas en modulation et fonctionne en roue libre.<br>• Le signal d’arrêt est appliqué, la sortie est active et le convertisseur suit la rampe de décélération jusqu’à ce qu’il soit en roue libre ou qu’il redémarre. Les temps de rampe, les protections et les fonctions d’arrêt prolongent cet état.<br>• <strong>Clignote pendant 3 secondes</strong> : Indique que la commande de démarrage est lancée, mais que le convertisseur ne parvient pas à démarrer.<br>• <strong>Off</strong> : Le convertisseur fonctionne, un signal de démarrage est appliqué, et la sortie est active. Cela inclut également la rampe, le fonctionnement sur référence et l’AMA.<br><strong>Remarque</strong> : Lorsqu’un défaut se produit sur le convertisseur, la LED est allumée même si la com-mande de démarrage est disponible. En cas d’événement de type défaut, si la commande de dé-marrage est désactivée et réactivée, la LED Off clignote.</td></tr>
<tr><td>9</td><td>Bouton Stop</td><td>Arrête le fonctionnement du convertisseur.</td></tr>
<tr><td>10</td><td>Bouton Info</td><td>Fournit des informations plus détaillées sur un événement survenu dans le convertisseur. La touche Info affiche également une aide contextuelle pour les paramètres.</td></tr>
<tr><td>11</td><td>Boutons fléchés et bouton OK</td><td>• <strong>Boutons fléchés</strong> : Permettent de naviguer entre les différents écrans et menus.<br>• <strong>[OK]</strong> : Principalement utilisé pour confirmer les sélections et les données sur l’écran du panneau de commande.</td></tr>
<tr><td>12</td><td>Bouton Home/Menu</td><td>Permet de basculer entre l’écran d’accueil et le menu du paramètre en cours afin de permettre un accès rapide aux informations d’état clés pendant la configuration des paramètres.</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>État du variateur sur le panneau</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Variateur prêt</td><td>Le variateur est sous tension et prêt à démarrer.</td></tr>
<tr><td>Fonctionnement sur référence</td><td>Le variateur fonctionne à la référence sélectionnée.</td></tr>
<tr><td>Fonctionnement à l’arrêt</td><td>Le variateur fonctionne avec la référence 0.</td></tr>
<tr><td>En cours d’arrêt</td><td>Le variateur se prépare à s’arrêter.</td></tr>
<tr><td>Arrêté</td><td>Le variateur est arrêté suite à une commande d’arrêt active.</td></tr>
<tr><td>En roue libre</td><td>Le variateur tourne en roue libre suite à une commande de roue libre active.</td></tr>
<tr><td>Arrêt rapide</td><td>Le variateur s’arrête suite à une commande d’arrêt rapide active.</td></tr>
</table>
</div>

<span id="page-39"></span>

**Tableau 9: Textes d’état du variateur - (suite)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>État du variateur sur le panneau</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Interverrouillage de démarrage</td><td>Le variateur est arrêté alors qu’une commande de démarrage est active. Pour redémarrer après le retrait du blocage, la commande de démarrage doit être supprimée et relancée.</td></tr>
<tr><td>Démarrage bloqué</td><td>Le variateur est dans un état empêchant le démarrage. Toutes les commandes de démar-rage sont ignorées.</td></tr>
<tr><td>Référence désactivée</td><td>La consigne du variateur a été désactivée avec le mot de contrôle PROFIdrive (voir 2.12.2 Mot de contrôle).</td></tr>
<tr><td>Inversion</td><td>Le variateur est en inversion suite à une commande d’inversion active.</td></tr>
<tr><td>Inversion sur référence</td><td>Le variateur est en inversion à la référence sélectionnée.</td></tr>
<tr><td>Moteur déconnecté</td><td>Le variateur a détecté un moteur déconnecté (voir le paramètre 4.5.3 Réponse moteur déconnecté dans 6.5.5 Protection (indice de menu 4.5)).</td></tr>
<tr><td>Défaut !</td><td>Le variateur a détecté un défaut. La condition de défaut n’est plus présente et le défaut peut être réinitialisé.</td></tr>
<tr><td>Défaut actif !</td><td>Le variateur a détecté un défaut actif. Le défaut ne peut pas être réinitialisé tant que la condition du défaut reste présente.</td></tr>
<tr><td>Défaut bloquant !</td><td>Le variateur a détecté un défaut nécessitant une intervention humaine. La réinitialisation du défaut nécessite un cycle de puissance avant que le variateur ne puisse être à nou-veau opérationnel.</td></tr>
<tr><td>Défaut ! En cours d’arrêt</td><td>Le variateur a détecté un défaut et va s’arrêter.</td></tr>
<tr><td>Défaut ! Déclassement</td><td>Le variateur déclasse sa sortie pour assurer la protection thermique du filtre harmonique avancé (voir le paramètre 3.4.3 Réponse commutateur thermique dans 6.4.5 Filtre harmo-nique avancé (indice de menu 3.4)).</td></tr>
<tr><td>Safe Torque Off (STO)</td><td>Le variateur tourne en roue libre suite à une commande STO active.</td></tr>
<tr><td>Arrêt de sécurité (SS1/SS2)</td><td>Le variateur s’arrête sur un ordre d’arrêt de sécurité.</td></tr>
<tr><td>Marche par à-coups</td><td>Le variateur fonctionne en mode marche par à-coups ou jogging.</td></tr>
<tr><td>Marche par à-coups à l’arrêt</td><td>Le variateur fonctionne en mode marche par à-coups avec la référence 0.</td></tr>
<tr><td>Marche par à-coups sur référence</td><td>Le variateur fonctionne en mode par à-coups avec la référence correspondante sélection-née.</td></tr>
<tr><td>Fonctionnement sur référence gelée</td><td>Le variateur fonctionne en mode référence gelée suite à un ordre de référence gelée actif.</td></tr>
<tr><td>Arrêt de la référence gelée en cours</td><td>Le variateur se met en mode arrêt suite à une commande d’arrêt active avec un ordre de référence gelée.</td></tr>
<tr><td>Fonctionnement/En cours d’arrêt/Marche par à-coups avec :<br>• Limite de puissance<br>• Limite de sous-tension<br>• Limite de surtension<br>• Limite de couple<br>• Limite de courant<br>• Vitesse limite</td><td>Le variateur est en marche, en cours d’arrêt ou en marche par à-coups et a dépassé la li-mite indiquée. Par exemple, Fonctionnement – Limite de puissance.<br>Certaines limites possibles sont indiquées dans la cellule de gauche.</td></tr>
<tr><td>AMA prêt</td><td>L’adaptation avancée au moteur est activée et attend la commande de démarrage.</td></tr>
<tr><td>AMA en cours</td><td>L’adaptation avancée au moteur fonctionne, mesurant les données du moteur.</td></tr>
</table>
</div>

![](../_img/p0039-04.png){width=702px}

<span id="page-40"></span>

**Tableau 9: Textes d’état du variateur - (suite)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>État du variateur sur le panneau</strong></th><th><strong>Description</strong></th></tr>
<tr><td>AMA terminée</td><td>L’adaptation avancée au moteur est terminée. Pour redémarrer le variateur, retirez-le, puis relancez la commande de démarrage.</td></tr>
<tr><td>Est. inertie prêt</td><td>L’estimation d’inertie est activée et attend la commande de démarrage.</td></tr>
<tr><td>Est. de l’inertie en cours</td><td>L’estimation d’inertie est en train de mesurer l’inertie du système.</td></tr>
<tr><td>Est. de l’inertie terminée</td><td>L’estimation de l’inertie est terminée. Pour redémarrer le variateur, retirez-le et relancez la commande de démarrage.</td></tr>
<tr><td>Mode sauvegarde 24 V</td><td>Le variateur est alimenté par l’alimentation de secours 24 V. Le module de puissance du variateur est désactivé.</td></tr>
<tr><td>Test de retour du moteur prêt</td><td>Le test de retour du moteur est activé et attend la commande de démarrage.</td></tr>
<tr><td>Test de retour du moteur en cours</td><td>Test de retour du moteur en cours, vérification des réglages de retour.</td></tr>
<tr><td>Réglage automatique en cours</td><td>Le réglage automatique du contrôleur de process est en cours, mesure les caractéris-tiques de l’installation.</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Action</strong></th><th><strong>Conditions préalables</strong></th><th><strong>Boutons</strong></th><th><strong>Temps d’activation</strong></th></tr>
<tr><td>Défilement rapide</td><td>Dans un menu ou une liste de choix</td><td>Flèches haut et bas</td><td>1 s pour s’activer</td></tr>
<tr><td>Réinitialiser aux réglages d’usine</td><td></td><td>Home + Retour + flèche bas</td><td>3 s pour s’activer</td></tr>
<tr><td>Verrouillage du clavier</td><td></td><td>Back</td><td>3 s pour s’activer ou se désacti-ver</td></tr>
<tr><td>Modification du point de consigne de référence</td><td>• L’écran d’Accueil est actif<br>• Le mode LOC est actif<br>• Contrôle autorisé</td><td>[OK]</td><td>Une seule pression</td></tr>
<tr><td>Réglage du contraste et de la lu-minosité de l’écran</td><td>L’écran d’Accueil est actif</td><td>Info + flèches</td><td>Pression simultanée en continu</td></tr>
<tr><td>Modifier la langue utilisée dans le panneau de commande</td><td>L’écran d’Accueil est actif</td><td>Info+Back</td><td>Une seule pression</td></tr>
</table>
</div>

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
