# 3.3 MyDrive® Insight

## 3.3.1 Présentation de MyDrive® Insight

MyDrive® Insight est un outil logiciel indépendant des plateformes, qui prend en charge la mise en service, la configuration et la surveillance de la série iC7. Voici quelques-unes des fonctionnalités clés :

- Configuration et mise en service simples et rapides

- Surveillance des variateurs dans le cadre des opérations quotidiennes

- Collecte des données et informations pour le dépannage, la maintenance et l’entretien

- Découverte et accès à plusieurs variateurs sur un réseau

- Interface utilisateur intuitive proposant des notifications et des visualisations sur les informations et événements du convertisseur en temps réel

- Contrôle PC pour effectuer des opérations comme le démarrage ou l’arrêt du variateur, la définition des références, la direction, le reset et la mise en roue libre du variateur

- Réalisation de mises à jour sur un ou plusieurs variateurs

- Sauvegarde et restauration des réglages des paramètres

- Enregistrement et analyse des données pour le dépannage

**REMARQUE :** La section est documentée pour MyDrive® Insight version 2.14.0 ou supérieure. Pour utiliser les dernières fonctions MyDrive® Insight, désinstallez les versions antérieures de MyDrive® Insight du poste de travail.

**REMARQUE :** La section MyDrive® Insight du guide d’application couvre des informations de base telles que la prise en main de MyDrive® Insight, l’accès et la visualisation ou la modification des paramètres, et le contrôle PC pour faire fonctionner le variateur à l’aide de MyDrive® Insight. Pour plus d’informations sur les différents écrans MyDrive®, l’aide intégrée dans MyDrive® Insight sera disponible dans les prochaines versions.

## 3.3.2 Prise en main de MyDrive® Insight

Tout d’abord, assurez-vous que MyDrive® Insight est bien installé sur l’appareil (PC ou portable). MyDrive Insight peut être téléchargé et installé à partir de MyDrive® Suite, disponible ici : <u>https://suite.mydrive.danfoss.com/</u>

**1.** Pour établir une connexion point à point entre le variateur et le dispositif, utilisez l’interface de communication X0 et le port Ethernet RJ45 sur le dispositif, à l’aide d’un câble Ethernet standard.

<span id="page-48"></span>

Si l’appareil n’a pas de port Ethernet RJ45 ou si celui-ci est déjà utilisé, un adaptateur conventionnel USB-C vers RJ45 peut être utilisé. Pour connecter plusieurs variateurs en même temps, utilisez un commutateur Ethernet entre le PC et l’unité de commande.

![](../_img/p0048-03.png){width=639px}

**Illustration 22: Connexion au PC**

   - **1** Commutateur Ethernet

**2.** Lorsque le variateur est mis sous tension et à l’état _Prêt_ , ouvrez MyDrive® Insight sur le dispositif et le variateur est reconnu.

**3.** Pour établir ou confirmer la connexion, cliquez sur le bouton fléché.

![](../_img/p0048-08.png){width=639px}

**Illustration 23: Confirmation de la connexion**

 Une fois la connexion établie, le variateur est signalé par un symbole de connexion vert dans MyDrive® Insight.

![](../_img/p0048-11.png){width=593px}

*Illustration 24: Connexion établie*

<span id="page-49"></span>

**4.** Pour interagir avec le variateur, accédez à l’écran requis dans MyDrive® Insight. L’image d’exemple montre l’écran _Informations sur l’appareil_ .

![](../_img/p0049-03.png){width=638px}

**Illustration 25: Informations sur l’appareil**

**REMARQUE :** Le guide d’application couvre des informations de base, comme l’accès aux paramètres et l’utilisation de MyDrive® Insight comme source de commande PC.

- 3.3.3 **Accès aux paramètres et explication des écrans des paramètres dans MyDrive® Insight**

   **1.** Pour accéder aux paramètres du variateur connecté, cliquez sur _Configuration et entretien_ .

   **2.** Cliquez sur _Paramètres_ > _En direct._

![](../_img/p0049-09.png){width=638px}

*Illustration 26: Configuration et entretien*

<span id="page-50"></span>

##### Interfaces utilisateur

![](../_img/p0050-02.png){width=593px}

**Illustration 27: Paramètres (En direct)**

- **1** Groupe de paramètres : Naviguer dans les **2** Champ Rechercher : Utiliser la fonction de différents groupes de paramètres du variateur. recherche pour trouver un paramètre spécifique.

- **3** Champ de valeur : Afficher et modifier la valeur ou **4** Bouton _Commande PC_ : Passez au contrôle via PC la sélection d’un paramètre. Tous les paramètres pour démarrer ou arrêter le variateur à l’aide de du variateur sont affichés sur l’écran Live. MyDrive® Insight.

![](../_img/p0050-06.png){width=316px}

      - **5** Favoris : Sélectionnez un paramètre comme favori en cliquant sur l’étoile dans la ligne correspondante. Ouvrez le panneau des favoris sur le côté droit de l’écran en cliquant sur l’étoile en haut de la page.

**3.** Navigation dans les groupes de paramètres.

   - **a.** Cliquez sur le groupe de paramètres (1) dans le panneau Live.

   - **b.** Cliquez sur le sous-groupe de paramètres (2).

   - **c.** Répétez l’étape 2 jusqu’à atteindre le niveau correct du sous-groupe de paramètres (3) pour trouver les paramètres spécifiques (4).

<span id="page-51"></span>

#### Interfaces utilisateur

![](../_img/p0051-02.png){width=618px}

**Illustration 28: Navigation dans les groupes de paramètres**

**REMARQUE :** Dans un sous-groupe de paramètres spécifique, seuls les paramètres correspondant à ce sousgroupe sont accessibles.

#### Recherche d’un paramètre spécifique

Saisissez le terme à rechercher dans le champ _Rechercher_ . La recherche renvoie tous les paramètres dont le nom contient le terme de la recherche.

Dans l’exemple suivant, tous les paramètres dont le nom comporte le terme _Bus CC_ sont répertoriés dans les résultats de recherche.

**REMARQUE :** Dans un groupe ou sous-groupe de paramètres spécifique, la recherche est limitée aux paramètres de cette sélection. Dans la Vue d’ensemble, la recherche est effectuée sur tous les paramètres.

![](../_img/p0051-09.png){width=682px}

**Illustration 29: Fonction de recherche**

![](../_img/p0051-11.png){width=703px}

<span id="page-52"></span>

## 3.3.4 Affichage et modification des réglages des paramètres

Dans un groupe de paramètres spécifique, tous les paramètres associés au groupe de paramètres sont affichés. En fonction du type d’accès du paramètre, il est possible d’afficher le réglage des paramètres ou de modifier la sélection ou la valeur actuelle du paramètre.

![](../_img/p0052-04.png){width=683px}

**Illustration 30: Vue d’ensemble des paramètres**

**Tableau 12: Tableau de légende**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Légende</strong></th><th><strong>Description</strong></th><th><strong>Plus d’informations</strong></th></tr>
<tr><td>1</td><td>Index</td><td>En fonction de l’arborescence du groupe de paramètres, l’indice détermine l’emplacement du paramètre. L’indice n’est pas utilisé comme identificateur unique d’un paramètre.</td></tr>
<tr><td>2</td><td>Name</td><td>Nom du paramètre.</td></tr>
<tr><td>3</td><td>Paramètres d’état</td><td>État actuel ou valeur actuelle d’un para-mètre. La valeur du paramètre est affichée en gris clair et ne peut pas être modifiée.</td></tr>
<tr><td>4</td><td>Selection parameters</td><td>Pour voir toutes les sélections disponibles pour le paramètre, cliquer sur la valeur dans le champ Valeur.</td></tr>
<tr><td>5</td><td>Range parameters</td><td>Il est possible de modifier la valeur du para-mètre en fonction des plages définies (va-leurs maximales et minimales).</td></tr>
<tr><td>6</td><td>Value</td><td>La valeur actuelle du paramètre.</td></tr>
<tr><td>7</td><td>Default</td><td>Le réglage d’usine (valeur par défaut) du paramètre.</td></tr>
<tr><td>8</td><td>Min et Max</td><td>Le cas échéant, les valeurs minimale et maximale du paramètre sont indiquées dans les champs Min et Max.</td></tr>
</table>
</div>

<span id="page-53"></span>

**Tableau 12: Tableau de légende - (suite)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Légende</strong></th><th><strong>Description</strong></th><th><strong>Plus d’informations</strong></th></tr>
<tr><td>9</td><td>Unit</td><td>Le cas échéant, l’unité du paramètre est af-fichée dans le champ Unit.</td></tr>
<tr><td>10</td><td>Number</td><td>L’identificateur unique de chaque para-mètre. L’identificateur est indépendant<br>et découplé des valeurs d’indice de para-mètre.</td></tr>
<tr><td>11</td><td>Aide</td><td>Cliquez sur le bouton ? pour voir une des-cription du paramètre. Pour une descrip-tion plus détaillée, voir le chapitre 6 Des-criptions des paramètres.</td></tr>
<tr><td>12</td><td>Favorites (étoile)</td><td>Cliquez sur l’icône Favorites pour ajouter le paramètre aux favoris.</td></tr>
</table>
</div>

## 3.3.5 PC Control : Fonctionnement du variateur à l’aide de MyDrive® Insight

Pour faire fonctionner le variateur à l’aide de la commande PC, cliquez sur le bouton _Control Panel_ dans MyDrive® Insight. L’illustration suivante montre les étapes requises pour faire fonctionner le variateur via MyDrive® Insight.

![](../_img/p0053-06.png){width=681px}

**Illustration 31: Fonctionnement du variateur à l’aide de MyDrive® Insight**

**1.** Cliquez sur le bouton _REQUEST CONTROL_ (1).

**2.** Pour confirmer que les conditions de fonctionnement sont sûres dans le cadre du contrôle du variateur à l’aide de MyDrive® Insight, cliquez sur _Continue_ (2).

<span id="page-54"></span>

**3.** Utilisez les boutons _START_ , _STOP_ , _COAST STOP_ (3) pour effectuer des opérations avec le variateur. Utilisez les curseurs (4) pour augmenter ou diminuer la vitesse de référence.

**4.** Pour réinitialiser le variateur en cas de défaut, cliquez sur _RESET FAULTS_ (5).

**5.** Pour faciliter l’accès, cliquez sur le bouton Punaise (6) pour afficher en permanence le panneau de commande à l’écran.

## 3.3.6 Datalogger

### 3.3.6.1 Présentation de Datalogger

L’enregistreur de données dans MyDrive Insight permet de surveiller les signaux et les informations associées pour les signaux sélectionnés.

![](../_img/p0054-08.png){width=683px}

**Illustration 32: Accès à Datalogger**

Pour accéder à la fonction Datalogger, sélectionnez le lecteur (1), puis accédez à _Logs & Reports_ > _Datalogger_ > _Parameter datalogger_ (2).

L’image suivante montre les commandes principales du Datalogger :

![](../_img/p0054-12.png){width=683px}

**Illustration 33: Écran du Datalogger**

- **1** Ouvre la fenêtre pour sélectionner les fichiers Datalogger **2** Liste des réglages du Datalogger. disponibles à consulter.

- **3** État du Datalogger.

- **4** Activer ou désactiver le Datalogger. Lorsqu’il est désactivé, tous les paramètres de configuration de l’enregistreur de données sont inactifs. Lorsqu’il est activé, l’enregistreur de données est actif et fonctionne selon les paramètres de configuration.

<span id="page-55"></span>

- **5** Activer le déclenchement forcé. La transition 0 à 1 (front **6** Armer le Datalogger. La transition 0 à 1 (front montant) montant) déclenche manuellement l’enregistreur de prépare l’enregistreur de données pour le déclenchement.

   - montant) déclenche manuellement l’enregistreur de données. Cette fonction est généralement utilisée avec des déclencheurs automatiques.

- **7** Appliquer tous les réglages modifiés.

### 3.3.6.2 Configuration de l’enregistreur de données

La configuration de l’enregistreur de données comporte 2 étapes principales :

- Configuration des signaux à enregistrer à l’aide de l’enregistreur de données.

- Configuration des paramètres de l’enregistreur de données.

   **1.** Ouvrez l’enregistreur de données

      - La vue _Settings_ s’ouvre.

   **2.** Entrez les réglages requis et souhaités.

![](../_img/p0055-12.png){width=638px}

**Illustration 34: Réglages du Datalogger**

Le tableau suivant décrit les éléments de l’interface utilisateur :

<span id="page-56"></span>

**Tableau 13: Champs de réglage du Datalogger**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Nom du champ</strong></th><th><strong>Description du champ</strong></th></tr>
<tr><td>Sample time (ms)</td><td>Entrez un temps d’échantillonnage en ms. Le temps d’échantillonnage réel dépend de la fréquence de commu-tation. Des réglages de taux d’échantillonnage rapide en-traînent une modification lente des données dans le journal correspondant.</td></tr>
<tr><td>Window time (s)</td><td>Définit la taille de la fenêtre de saisie. Saisissez la durée de la fenêtre en secondes.<br>Des taux d’échantillonnage élevés et des temps de capture importants qui entraînent de grands fichiers de capture peuvent être rejetés lorsque la configuration est appliquée.</td></tr>
<tr><td>Storage</td><td>Sélectionnez l’emplacement de stockage des fichiers du data-logger. Les sélections disponibles sont :<br>• <strong>RAM</strong> : Les réglages sont stockés dans la RAM du variateur.<br>• <strong>Flash</strong> : Les réglages sont stockés dans la mémoire flash du variateur.<br>• <strong>SD card</strong> : Les données sont stockées sur la carte micro-SD (en option).<br>Les cartes micro-SD prises en charge sont : SD, SDHC ou SDXC qui doivent être formatées pour les systèmes de fichiers FAT32. Le type SDHC est recommandé, car ces cartes sont li-vrées préformatées en FAT32.</td></tr>
<tr><td>Position de déclenchement (s)</td><td>Réglez le curseur pour positionner le déclencheur. Si la po-sition de déclenchement est réglée sur 0, l’enregistrement<br>de l’enregistreur de données commence au moment du déclenchement. Si elle est réglée sur une valeur négative, l’enregistrement de l’enregistreur de données commence après le déclenchement. Si elle est réglée sur une valeur posi-tive, l’enregistrement de l’enregistreur de données commence avant le déclenchement.</td></tr>
</table>
</div>

<span id="page-57"></span>

#### Interfaces utilisateur

**Tableau 13: Champs de réglage du Datalogger - (suite)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Nom du champ</strong></th><th><strong>Description du champ</strong></th></tr>
<tr><td>Type de déclenchement</td><td>Voici les types de déclenchement :<br>• <strong>No trigger</strong> (déclenchement manuel uniquement).<br>• <strong>Equal</strong> se déclenche lorsque la valeur de la variable source de déclenchement est égale au niveau 1.<br>• <strong>Not equal</strong> se déclenche lorsque la valeur de la variable source de déclenchement n’est pas égale au niveau 1.<br>• <strong>Greater than</strong> se déclenche lorsque la valeur de la variable source de déclenchement est supérieure au niveau 1.<br>• <strong>Greater than or equal to</strong> se déclenche lorsque la valeur de la variable source de déclenchement est supérieure ou égale au niveau 1.<br>• <strong>Less than</strong> se déclenche lorsque la valeur de la variable source de déclenchement est inférieure au niveau 1.<br>• <strong>Less than or equal to</strong> se déclenche lorsque la valeur de la variable source de déclenchement est inférieure ou égale au niveau 1.<br>• <strong>Rising edge</strong> se déclenche lorsque la valeur de la variable source de déclenchement dépasse le niveau 1. Si la source de déclenchement est déjà supérieure au niveau 1, le déclenchement doit d’abord descendre en dessous du niveau de déclenchement.<br>• <strong>Falling edge</strong> se déclenche lorsque la valeur de la variable source de déclenchement est inférieure au niveau 1. Si la source de déclenchement est déjà en dessous du niveau 1, le déclenchement doit d’abord remonter au-dessus du niveau de déclenchement.</td></tr>
<tr><td>Niveau de déclenchement 1</td><td>Définit le niveau de déclenchement associé au type de dé-clenchement défini. Ce niveau est utilisé pour tous les types de déclenchement à un niveau. L’entrée dans le champ défi-nit le niveau de déclenchement inférieur pour les types de dé-clenchement à fenêtre, comme dans les limites et hors limites.</td></tr>
<tr><td>File name</td><td>Nom du fichier pour l’enregistrement de l’enregistreur de données.</td></tr>
<tr><td>Overwrite</td><td>Pour activer ou désactiver la fonction d’écrasement, cliquez sur le bouton Overwrite.<br>• <strong>On</strong> : L’écrasement est activé. Un numéro de fichier n’est pas joint au fichier de journal de données. L’enregistreur de données écrase un fichier de journal de données précédent.<br>• <strong>Off</strong> : L’écrasement est désactivé. Un numéro de fichier<br>est joint au fichier de journal. Pour chaque journal de données, le fichier de journal de données est incrémenté et le précédent n’est pas écrasé.</td></tr>
</table>
</div>

<span id="page-58"></span>

**Tableau 13: Champs de réglage du Datalogger - (suite)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Nom du champ</strong></th><th><strong>Description du champ</strong></th></tr>
<tr><td>Next file number</td><td>Le numéro saisi dans ce champ est joint au fichier de jour-<br>nal de données initial. Une entrée dans le champ est utile lorsque des journaux de données précédents sont dispo-nibles dans le variateur. Le numéro est incrémenté automa-tiquement à chaque enregistrement de journal de données lorsque l’entrée dans Numéro de fichier suivant est activée.</td></tr>
<tr><td>Trigger mode</td><td>Sélectionnez l’un des modes de déclenchement suivants :<br>• <strong>Single :</strong> Après un enregistrement de journal de données, l’enregistreur de données doit être réarmé avant qu’un autre déclenchement ne soit autorisé.<br>• <strong>Auto :</strong> Après un enregistrement dans le journal<br>de données, l’enregistreur de données se réarme automatiquement et commence à accepter les déclenchements.</td></tr>
</table>
</div>

<span id="page-59"></span>

![](../_img/p0059-01.png){width=113px}

**Tableau 13: Champs de réglage du Datalogger - (suite)**

![](../_img/p0059-03.png){width=659px}

*Illustration 35: Liste des sources de déclenchement*

*Illustration 36: Liste des signaux*

![](../_img/p0059-04.png){width=152px}

<span id="page-60"></span>

**Interfaces utilisateur**

![](../_img/p0060-02.png){width=701px}

**Illustration 37: Appliquer les réglages**

-  Après la sélection du signal et les réglages de l’enregistreur de données, celui-ci est prêt à enregistrer les journaux. Pour afficher un fichier de journal de données enregistré, cliquez sur l’icône illustrée dans la figure suivante.

![](../_img/p0060-05.png){width=643px}

**Illustration 38: Icône d’affichage de l’enregistreur de données**

## 3.3.7 Sauvegarde et restauration

### 3.3.7.1 Sauvegarde MyDrive® Insight

La fonction Sauvegarde dans MyDrive® Insight permet d’enregistrer les réglages des paramètres du variateur dans un fichier de projet MyDrive® Insight ou sur le variateur (panneau de commande, mémoire flash de la carte de commande ou carte micro-SD en option).

Pour utiliser la carte micro-SD comme dispositif de stockage, celle-ci doit être introduite dans l’emplacement du module d’interface situé derrière le panneau de commande, comme indiqué sur l’illustration suivante.

![](../_img/p0060-11.png){width=683px}

**Illustration 39: Emplacement de carte micro-SD**

- **1** L’emplacement de la carte micro-SD

Les types de cartes micro-SD pris en charge par le module d’interface sont les suivants. La carte doit être formatée pour le système de fichiers FAT32.

- Carte Secure Digital (SD)

- Secure Digital High Capacity (SDHC)

- Secure Digital Extended Capacity (SDXC)

**REMARQUE :** Les cartes SDHC sont recommandées, car elles sont livrées préformatées en FAT32.

### 3.3.7.2 Sauvegarde du variateur

**1.** Pour sauvegarder le variateur, sélectionnez-le, puis accédez à _Configuration et entretien_ > _Paramètres_ > _En direct_ .

<span id="page-61"></span>

**2.** Cliquez sur l’icône de destination de sauvegarde illustrée dans la figure suivante.

![](../_img/p0061-03.png){width=638px}

**Illustration 40: Icône d’emplacement de sauvegarde**

      -  Un écran permettant de sélectionner l’emplacement de sauvegarde s’ouvre. Les emplacements pour la sauvegarde sont :

         - ¢ **Projet :** Sauvegarder un projet existant ou un nouveau projet.

         - ¢ **Système de fichiers du dispositif :** Créez une sauvegarde sur l’un des dispositifs de mémoire disponibles du variateur.

   **3.** Cliquez sur _Next_ .

   **4.** Cette étape dépend de l’emplacement de sauvegarde sélectionné :

      - **a.** Si _Projet_ a été sélectionné, indiquez un nom et une description pour le fichier de sauvegarde.

      - **b.** Si _Système de fichiers de l'appareil_ a été sélectionné, choisissez l’emplacement de la sauvegarde. Les sélections sont panneau de commande, Flash, RAM ou une carte micro-SD (en option). Il est également possible de spécifier un nom pour le fichier de sauvegarde.

   **5.** Cliquez sur _Sauvegarde_ pour démarrer la sauvegarde.

-  Une fois la sauvegarde terminée, un écran s’affiche pour vous en informer. Si une sauvegarde _Projet_ a été créée, elle s’affiche dans le menu de l’appareil dans la section _Paramètres_ .

<span id="page-62"></span>

![](../_img/p0062-02.png){width=691px}

*Illustration 41: Fichier de sauvegarde dans le menu*

### 3.3.7.3 Restauration des données sur le variateur

**1.** Pour restaurer des données sur le variateur, sélectionnez-le, puis accédez à _Configuration et entretien_ > _Paramètres_ > _En direct_ .

**2.** Cliquez sur l’icône _Restaurer données_ illustrée dans l’image suivante.

![](../_img/p0062-06.png){width=639px}

**Illustration 42: Icône de restauration des données**

**3.** Sélectionnez la source des données à restaurer sur le variateur.

<span id="page-63"></span>

![](../_img/p0063-02.png){width=638px}

**Illustration 43: Source des données à restaurer**

**4.** Cliquez sur _Next_ pour sélectionner l’appareil source de sauvegarde et afficher les fichiers de sauvegarde disponibles.

**5.** Si _Projet_ est la source, sélectionnez la sauvegarde à restaurer. Cliquez sur _Next_ .

![](../_img/p0063-06.png){width=637px}

**Illustration 44: Sélection de la sauvegarde**

**6.** Le système affiche un résumé du projet à restaurer et indique l’appareil sur lequel il sera restauré. Cliquez sur _Next_ .

<span id="page-64"></span>

![](../_img/p0064-02.png){width=639px}

**Illustration 45: Résumé de la restauration**

**7.** Sélectionnez les fichiers de restauration des données sur le variateur, comme illustré ci-dessous, puis cliquez sur _Next_ .

Il est possible d’inclure ou d’exclure les réglages du port Ethernet lors de la restauration des données. Il est également possible de restaurer des personnalisations, notamment des mappages d’interface Modbus.

![](../_img/p0064-06.png){width=639px}

![](../_img/p0064-07.png){width=161px}

*Illustration 46: Restaurer données*

**8.** Pour confirmer l’action de restauration, cliquez sur _Restaurer_ .

<span id="page-65"></span>

**Interfaces utilisateur**

![](../_img/p0065-02.png){width=218px}

*Illustration 47: Confirmation de la restauration*

 Si la restauration des données a réussi, un message apparaît.

<span id="page-66"></span>
