# 5 Mise en service

## 5.1 Consignes de sécurité

Voir le chapitre 2 Sécurité pour connaître les consignes de sécurité générales.

**AVERTISSEMENT**

#### HAUTE TENSION

**Les variateurs de fréquence contiennent des tensions élevées lorsqu'ils sont reliés à l'alimentation secteur CA. L'installation, le démarrage et la maintenance doivent être réalisés par du personnel qualifié uniquement. Le non-respect de cette consigne peut entraîner la mort ou des blessures graves.**

- **L'installation, le démarrage et la maintenance doivent être effectués uniquement par du personnel qualifié.**

**Avant de mettre sous tension :**

1. Fermer correctement le cache.

2. Vérifier que tous les presse-étoupes sont bien serrés.

3. S'assurer que l'alimentation d'entrée de l'unité est désactivée et verrouillée. Ne pas compter sur les sectionneurs du variateur de fréquence pour l'isolation de l'alimentation d'entrée.

4. Vérifier l’absence de tension aux bornes d’entrée L1 (91), L2 (92) et L3 (93), phase-phase et phaseterre.

5. Vérifier l’absence de tension aux bornes de sortie 96 (U), 97 (V) et 98 (W), phase-phase et phaseterre.

6. Contrôler la continuité du moteur en mesurant les valeurs en Ω aux bornes U-V (96-97), V-W (97-98) et W-U (98-96).

7. Vérifier la bonne mise à la terre du variateur de fréquence et du moteur.

8. Inspecter le variateur de fréquence pour détecter les connexions desserrées sur les bornes.

9. Contrôler que la tension d’alimentation correspond bien à la tension du variateur de fréquence et du moteur.

## 5.2 Application de l'alimentation

Appliquer une tension au variateur de fréquence en procédant comme suit :

1. S'assurer que la tension d'entrée est équilibrée avec une marge de 3 %. Si ce n'est pas le cas, corriger le déséquilibre de la tension d'entrée avant de continuer. Répéter la procédure après avoir corrigé la tension.

2. S'assurer que le câblage des équipements optionnels est adapté à l'application.

3. Veiller à ce que tous les dispositifs de l'opérateur soient réglés sur la position OFF. Les portes du panneau doivent être fermées et les couvercles correctement fixés.

4. Mettre l’unité sous tension. Ne pas démarrer le variateur de fréquence pour le moment. Pour les unités avec un sectionneur, utiliser la position ON pour appliquer une tension au variateur de fréquence.

## 5.3 Utilisation du panneau de commande local

Le variateur de fréquence prend en charge le panneau de commande local numérique (NLCP), le panneau de commande local graphique (GLCP) et le couvercle aveugle. Cette section décrit comment utiliser le NLCP et le GLCP.

**AVIS!**

**Le variateur de fréquence peut être programmé à partir d'un ordinateur dans le Logiciel de programmation MCT 10 via un port de communication RS485 ou USB. Ce logiciel peut être commandé à l'aide de la référence 130B1000 ou téléchargé sur le site Internet de Danfoss : [drives.danfoss.com/downloads/pc-tools/#/.](http://drives.danfoss.com/downloads/pc-tools/#/)**

### 5.3.1 Panneau de commande local numérique (NLCP)

Le panneau de commande local numérique (NLCP) est divisé en 4 sections fonctionnelles.

A. Afficheur numérique

B. Touche Menu

C. Touches de navigation et voyants (LED)

D. Touches d'exploitation et voyants (LED)

<span id="page-30"></span>

![](_img/p0030-03.png){width=308px}

**Illustration 5.1 Vue du NLCP**

##### A. Afficheur numérique

L'écran LCD est rétroéclairé et comprend une ligne numérique. Toutes les données sont affichées sur le NLCP.

![](_img/p0030-07.png){width=313px}

##### B. Touche Menu

Appuyer sur la touche [Menu] pour alterner entre état, menu rapide et menu principal.

##### C. Touches de navigation et voyants (LED)

![](_img/p0030-11.png){width=313px}

**Tableau 5.2 Légende de l'Illustration 5.1, Voyants (LED)**

![](_img/p0030-13.png){width=313px}

![](_img/p0030-14.png){width=247px}

*Tableau 5.3 Légende de l'Illustration 5.1, Touches de*

**Tableau 5.1 Légende de l'Illustration 5.1, Section A**

![](_img/p0030-16.png){width=157px}

**Illustration 5.2 Affichage**

<span id="page-31"></span>

##### D. Touches d’exploitation et voyants (LED)

![](_img/p0031-04.png){width=313px}

**Tableau 5.4 Légende de l'Illustration 5.1, Section D**

**AVERTISSEMENT**

#### DANGER ÉLECTRIQUE

**Même après l'activation de la touche [Off/Reset], une tension est présente aux bornes du variateur de fréquence. La touche [Off/Reset] ne déconnecte pas le variateur de fréquence du secteur. Tout contact avec les parties sous tension peut entraîner le décès ou des blessures graves.**

- **Ne toucher aucune pièce sous tension.**

![](_img/p0031-10.png){width=110px}

**Illustration 5.3 Fonction de la touche droite**

[►] peut aussi servir à se déplacer entre les groupes de paramètres. Dans le menu principal, appuyer sur [►] pour accéder au premier paramètre dans le groupe de paramètres suivant (par exemple, pour passer de paramétre 0-03 Réglages régionaux [0] International à paramétre 1-00 Mode Config. [0] Boucle ouverte vitesse).

**AVIS!**

### 5.3.2 Fonction de la touche droite du NLCP

Appuyer sur [►] pour modifier l'un des 4 chiffres sur l'écran individuellement. Lorsque la touche [►] est activée une fois, le curseur se déplace sur le premier chiffre et le chiffre commence à clignoter comme indiqué sur l'Illustration 5.3. Appuyer sur [▲] et [▼] pour changer la valeur. Appuyer sur [►] ne change pas la valeur des chiffres et ne déplace pas la virgule.

**Pendant le démarrage, le LCP affiche le message INITIALISATION. Lorsque ce message n'apparaît plus, le variateur de fréquence est prêt à fonctionner. L'ajout ou le retrait d'options peut prolonger le temps du démarrage.**

### 5.3.3 Menu rapide du NLCP

Le menu rapide permet d'accéder facilement aux paramètres les plus fréquemment utilisés.

1. Pour entrer dans le menu rapide, appuyer sur la touche [Menu] jusqu'à ce que l'indicateur à l'écran se place au-dessus de Quick Menu.

2. Appuyer sur [▲] [▼] pour sélectionner QM1 ou QM2, puis appuyer sur [OK].

3. Appuyer sur [▲] [▼] pour se déplacer d'un paramètre à l'autre dans le menu rapide.

4. Appuyer sur [OK] pour sélectionner un paramètre.

5. Appuyer sur [▲] [▼] pour modifier la valeur de réglage d’un paramètre.

<span id="page-32"></span>

6. Appuyer sur [OK] pour accepter la modification.

7. Pour quitter, appuyer sur [Back] deux fois (ou 3 fois depuis QM2 et QM3) pour accéder à Status ou appuyer sur [Menu] une fois pour accéder au menu principal.

######

![](_img/p0032-07.png){width=566px}

<span id="page-33"></span>

### 5.3.4 Menu principal du NLCP

Le menu principal permet d'accéder à l'ensemble des paramètres.

1. Pour entrer dans le menu principal, appuyer sur [Menu] jusqu'à ce que l'indicateur à l'écran se place au-dessus de Main Menu.

2. [▲] [▼] : parcourir les groupes de paramètres.

3. Appuyer sur [OK] pour sélectionner un groupe de paramètres.

4. [▲] [▼] : se déplacer entre les paramètres d'un groupe spécifique.

5. Appuyer sur [OK] pour sélectionner le paramètre.

6. [►] et [▲]/[▼] : régler/modifier la valeur du paramètre.

7. Appuyer sur [OK] pour accepter la valeur.

8. Pour quitter, appuyer sur [Back] deux fois (ou 3 fois pour les paramètres de tableau) pour accéder au menu principal ou appuyer sur [Menu] une fois pour accéder à État.

Voir l'Illustration 5.5, l'Illustration 5.6 et l'Illustration 5.7 pour savoir comment modifier la valeur des paramètres continus, énumérés et de tableau respectivement. Les actions représentées sur les illustrations sont décrites dans le Tableau 5.5, le Tableau 5.6 et le Tableau 5.7.

![](_img/p0033-14.png){width=259px}

**Illustration 5.5 Interactions dans Main Menu - Paramètres continus**

![](_img/p0033-16.png){width=313px}

**Tableau 5.5 Modification des valeurs dans les paramètres continus**

<span id="page-34"></span>

Pour les paramètres énumérés, l'interaction est similaire, mais la valeur du paramètre est indiquée entre crochets à cause de la limitation des chiffres (4 grands chiffres) sur le NLCP et la valeur énumérée peut dépasser 99. Lorsque la valeur énumérée est supérieure à 99, le LCP peut seulement afficher le premier crochet.

![](_img/p0034-04.png){width=308px}

**Illustration 5.6 Interactions dans Main Menu - Paramètres énumérés**

![](_img/p0034-06.png){width=313px}

**Tableau 5.6 Modification des valeurs dans les paramètres énumérés**

Les paramètres de tableau fonctionnent de la manière suivante :

![](_img/p0034-09.png){width=303px}

**Illustration 5.7 Interactions dans Main Menu - Paramètres de tableau**

![](_img/p0034-11.png){width=313px}

**Tableau 5.7 Modification des valeurs dans les paramètres de tableau**

<span id="page-35"></span>

### 5.3.5 Panneau de commande local graphique (GLCP)

Le GLCP est divisé en 4 groupes fonctionnels (voir l'Illustration 5.8).

- A. Zone d'affichage

- B. Touches de menu de l'affichage

|**Affichage**|**Numéro de paramètre**|**Réglage par défaut**|
|---|---|---|
|1|0-20|[1602] Réf. [%]|
|2|0-21|[1614] Courant moteur|
|3|0-22|[1610] Puissance moteur<br>[kW]|
|4|0-23|[1613] Fréquence moteur|
|5|0-24|[1502] Compteur kWh|

**Tableau 5.8 Légende de l'Illustration 5.8, Zone d'affichage**

- C. Touches de navigation et voyants (LED)

- D. Touches d'exploitation et reset

![](_img/p0035-11.png){width=308px}

**Illustration 5.8 Panneau de commande local graphique (GLCP)**

##### A. Zone d’affichage

La zone d'affichage est activée lorsque le variateur de fréquence est alimenté par la tension secteur, par une borne du circuit CC ou par une alimentation externe 24 V CC.

L'information affichée sur le LCP peut être personnalisée pour les applications de l'utilisateur. Sélectionner les options dans le menu rapide Q3-13 Régl. affichage.

##### B. Touches de menu de l'affichage

Les touches de menu permettent d'accéder aux menus, de configurer des paramètres, de naviguer parmi les modes d'affichage d'état en fonctionnement normal et de visualiser des données de la mémoire des défauts.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th><strong>Touche</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>6</td><td>Status</td><td>Indique les informations d’exploitation.</td></tr>
<tr><td>7</td><td>Quick Menu</td><td>Permet d'accéder aux paramètres de programmation pour des instructions de conﬁguration initiale et de nombreuses instructions détaillées pour l'application.</td></tr>
<tr><td>8</td><td>Main Menu</td><td><sup>Permet d'accéder à tous les paramètres de</sup> programmation.</td></tr>
<tr><td>9</td><td>Alarm Log</td><td>Aﬃche une liste des avertissements actuels, les 10 dernières alarmes et le journal de maintenance.</td></tr>
</table>
</div>

**Tableau 5.9 Légende de l'Illustration 5.8, Touches de menu de l'affichage**

##### C. Touches de navigation et voyants (LED)

Les touches de navigation servent à programmer des fonctions et à déplacer le curseur à l’écran. Elles peuvent aussi permettre de commander la vitesse en mode local. Trois voyants d'état du variateur de fréquence se trouvent également dans cette zone.

||**Touche**|**Fonction**|
|---|---|---|
|10|Back|Renvoie à l’étape ou à la liste du niveau<br>précédent de la structure de menu.|
|11|Cancel|Annule la dernière modification ou<br>commande tant que le mode d’affichage n’a<br>pas été modifié.|
|12|Info|Utiliser pour lire une définition de la fonction<br>affichée.|
|13|Touches de<br>navigation|Utiliser les 4 touches de navigation pour se<br>déplacer entre les options du menu.|
|14|OK|Appuyer sur OK pour accéder aux groupes<br>de paramètres ou pour activer un choix.|

**Tableau 5.10 Légende de l'Illustration 5.8, Touches de navigation**

<span id="page-36"></span>

||**Voyant**|**Couleur**|**Fonction**|
|---|---|---|---|
|15|On|Vert|Le voyant On s'allume lorsque le<br>variateur de fréquence est<br>alimenté par la tension secteur, par<br>une borne du circuit CC ou par<br>une alimentation externe 24 V.|
|16|Warn|Jaune|Lorsque des conditions d'avertis-<br>sement sont présentes, le voyant<br>jaune Warn s'allume et un texte<br>apparaît dans la zone d'affichage<br>pour signaler le problème.|
|17|Alarm|Rouge|Une condition de panne entraîne<br>le clignotement du voyant<br>d'alarme rouge et un message<br>s'affiche.|

**Tableau 5.11 Légende de l'Illustration 5.8, Voyants (LED)**

##### D. Touches d'exploitation et reset

Les touches d'exploitation se trouvent en bas du LCP.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th><strong>Touche</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>18</td><td>Hand On</td><td>Démarre le variateur de fréquence en mode Hand On.<br><strong>•</strong> Un signal d'arrêt externe via une entrée de commande ou la communication série annule la commande locale (Hand On).</td></tr>
<tr><td>19</td><td>Oﬀ</td><td>Arrête le moteur, mais ne coupe pas la tension appliquée au variateur de fréquence.</td></tr>
<tr><td>20</td><td>Auto On</td><td>Met le système en mode d'exploitation à distance.<br><strong>•</strong> <sup>Répond à un ordre de démarrage externe</sup> via des bornes de commande ou la communication série.</td></tr>
<tr><td>21</td><td>Reset</td><td>Réinitialise le variateur de fréquence manuel-lement après qu'une panne a été corrigée.</td></tr>
</table>
</div>

**Tableau 5.12 Légende de l'Illustration 5.8, Touches d'exploitation et reset**

**AVIS!**

**Pour ajuster le contraste de l'affichage, appuyer sur [Status] et sur les touches [** ▲ **]/[** ▼ **].**

### 5.3.6 Réglage des paramètres

La réalisation d'une programmation correcte des applications nécessite souvent de régler des fonctions dans plusieurs paramètres connexes. Les détails des paramètres sont indiqués au chapitre 10.2 Structure du menu des paramètres.

Les données de programmation sont enregistrées en interne sur le variateur de fréquence.

- Pour la sauvegarde, charger les données dans la mémoire du LCP.

- Pour télécharger des données vers un autre variateur de fréquence, connecter le LCP à cette unité et télécharger les réglages enregistrés.

- La restauration des réglages d'usine par défaut ne modifie pas les données stockées dans la mémoire du LCP.

### 5.3.7 Modification des réglages des paramètres à l'aide du GLCP

Accéder aux réglages des paramètres et les modifier à partir de Quick Menu ou de Main Menu. Quick Menu permet uniquement d'accéder à un nombre limité de paramètres.

1. Appuyer sur [Quick Menu] ou [Main Menu] sur le LCP.

2. Appuyer sur [▲] [▼] pour se déplacer dans les groupes de paramètres et sur [OK] pour sélectionner un groupe de paramètres.

3. Appuyer sur [▲] [▼] pour se déplacer entre les paramètres et sur [OK] pour sélectionner un paramètre.

4. Appuyer sur [▲] [▼] pour modifier la valeur de réglage d’un paramètre.

5. Appuyer sur [◄] [►] pour changer de chiffre quand un paramètre décimal est en cours de modification.

6. Appuyer sur [OK] pour accepter la modification.

7. Appuyer deux fois sur [Back] pour entrer dans Status, ou appuyer sur [Main Menu] une fois pour accéder au menu principal.

<span id="page-37"></span>

##### Afficher les modifications

Quick Menu Q5 - Changes Made répertorie tous les paramètres modifiés par rapport aux réglages d'usine.

- La liste indique uniquement les paramètres qui ont été modifiés dans la modification en cours.

- Les paramètres restaurés aux valeurs par défaut ne sont pas répertoriés.

- Le message Vide indique qu’aucun paramètre n’a été modifié.

### 5.3.8 Chargement/téléchargement de données depuis/vers le LCP

- L'initialisation manuelle efface toutes les données du moteur, de programmation, de localisation et de surveillance et restaure les réglages d'usine par défaut.

##### Procédure d'initialisation recommandée, via le

##### paramétre 14-22 Mod. exploitation

      1. Sélectionner le paramétre 14-22 Mod. exploitation puis appuyer sur [OK].

      2. Sélectionner [2] Restaura° régl.usine puis appuyer sur [OK].

      3. Mettre l'unité hors tension et attendre que l'affichage s'éteigne.

      4. Mettre l’unité sous tension.

   1. Appuyer sur [Off] pour arrêter le moteur avant de charger ou télécharger des données.

   2. Appuyer sur [Main Menu] paramétre 0-50 Copie LCP puis sur [OK].

   3. Sélectionner [1] Lect.PAR.LCP pour charger les données vers le LCP ou [2] Ecrit.PAR. LCP pour télécharger les données depuis le LCP.

   4. Appuyer sur [OK]. Une barre de progression indique l'avancement du chargement ou du téléchargement.

   5. Appuyer sur [Hand On] ou [Auto On] pour revenir au fonctionnement normal.

- 5.3.9 Restauration des réglages par défaut à l'aide du LCP

**AVIS!**

**Risque de perte de la programmation, des données moteur, de la localisation et des dossiers de surveillance lors de la restauration des réglages par défaut. Pour réaliser une sauvegarde, charger les données vers le LCP avant l'initialisation.**

Les réglages des paramètres par défaut sont restaurés lors du démarrage. Celui-ci peut prendre plus de temps que la normale.

5. L'alarme 80, Drive initialised s'affiche.

6. Appuyer sur [Reset] pour revenir au mode d'exploitation.

##### Procédure d'initialisation manuelle

1. Mettre l'unité hors tension et attendre que l'affichage s'éteigne.

2. Appuyer simultanément sur [Status], [Main Menu] et [OK] sur le GLCP ou sur [Menu] et [OK] sur le NLCP lors de la mise sous tension de l'unité (environ 5 s ou jusqu'à ce qu'un clic retentisse et que le ventilateur démarre).

Les réglages des paramètres par défaut sont restaurés pendant le démarrage. Celui-ci peut prendre plus de temps que la normale.

L'initialisation manuelle ne réinitialise pas les informations suivantes :

- Paramétre 15-00 Heures mises ss tension.

- Paramétre 15-03 Mise sous tension.

Pour restaurer les paramètres par défaut, initialiser le variateur de fréquence. L'initialisation peut se faire via le paramétre 14-22 Mod. exploitation (recommandé) ou manuellement. L'initialisation ne réinitialise pas les réglages du paramétre 1-06 Sens horaire et du paramétre 0-03 Réglages régionaux.

   - Paramétre 15-04 Surtemp.

   - Paramétre 15-05 Surtension.

- L'initialisation à l'aide du paramétre 14-22 Mod. exploitation ne réinitialise pas les réglages du variateur de fréquence tels que les heures de fonctionnement, les sélections de communication série, le journal des pannes, le journal des alarmes et les autres fonctions de surveillance.

<span id="page-38"></span>

## 5.4 Programmation de base

### 5.4.1 Configuration de moteur asynchrone

Saisir les données du moteur suivantes dans l'ordre indiqué. Ces informations sont disponibles sur la plaque signalétique du moteur.

1. Paramétre 1-20 Puissance moteur [kW].

2. Paramétre 1-22 Tension moteur.

##### Programmation des données du moteur

Une fois l'une des options de moteur PM sélectionnée au paramétre 1-10 Construction moteur, les paramètres liés au moteur PM dans les groupes de paramètres 1-2* Motor Data, 1-3* Données mot. av. I et 1-4* Données mot. av. II sont actifs.

Les informations sont disponibles sur la plaque signalétique du moteur et sur la fiche technique du moteur.

Programmer les paramètres suivants dans l'ordre donné :

   1. Paramétre 1-24 Courant moteur.

3. Paramétre 1-23 Fréq. moteur.

4. Paramétre 1-24 Courant moteur.

   2. Paramétre 1-26 Couple nominal cont. moteur.

   3. Paramétre 1-25 Vit.nom.moteur.

5. Paramétre 1-25 Vit.nom.moteur.

4. Paramétre 1-39 Pôles moteur.

Pour une performance optimale en mode VVC<sup>+</sup> , des données de moteur supplémentaires sont nécessaires pour le réglage des paramètres suivants.

6. Paramétre 1-30 Résistance stator (Rs).

7. Paramétre 1-31 Résistance rotor (Rr).

8. Paramétre 1-33 Réactance fuite stator (X1).

9. Paramétre 1-35 Réactance principale (Xh).

Les données sont disponibles sur la fiche technique du moteur (ces données ne sont généralement pas disponibles sur la plaque signalétique du moteur). Lancer une AMA complète à l'aide du paramétre 1-29 Adaptation auto. au moteur (AMA) [1] AMA activée compl. ou saisir les paramètres manuellement.

##### Ajustement en fonction des applications en mode VVC<sup>+</sup>

VVC<sup>+</sup> est le mode de commande le plus robuste. Dans la plupart des situations, il assure un fonctionnement optimal sans nécessiter aucun autre réglage. Lancer une AMA complète pour assurer une performance optimale.

### 5.4.2 Configuration de moteur PM en VVC<sup>+</sup>

**Étapes de programmation initiale**

1. Régler le paramétre 1-10 Construction moteur sur les options suivantes pour activer l'exploitation de moteur PM :

   - 1a [1] PM, non salient SPM

   - 1b [3] PM, salient IPM

2. Sélectionner [0] Boucle ouverte vitesse au paramétre 1-00 Mode Config.

**AVIS!**

**Le retour codeur n'est pas pris en charge pour les moteurs PM.**

5. Paramétre 1-30 Résistance stator (Rs). Saisir la résistance des enroulements du stator de la phase au commun (Rs). Si seules les données phase à phase sont disponibles, diviser la valeur phase à phase par 2 pour obtenir la valeur de la phase au commun (point étoile).

   - Il est aussi possible de mesurer la valeur avec un ohmmètre, qui tient également compte de la résistance du câble. Diviser la valeur mesurée par 2 et saisir le résultat.

6. Paramétre 1-37 Inductance axe d (Ld). Saisir l'inductance de l'axe direct du moteur PM de la phase au commun.

   - Si seules les données phase à phase sont disponibles, diviser la valeur phase à phase par 2 pour obtenir la valeur de la phase au commun (point étoile).

Il est aussi possible de mesurer la valeur avec un inductancemètre, qui tient également compte de l'inductance du câble. Diviser la valeur mesurée par 2 et saisir le résultat.

7. Paramétre 1-40 FCEM à 1000 tr/min. Saisir la force contre-électromotrice du moteur PM phase à phase à la vitesse mécanique de 1 000 tr/min (valeur efficace). La force contreélectromotrice est la tension générée par un moteur PM lorsqu'aucun variateur de fréquence n'est connecté et que l'arbre est tourné vers l'extérieur. Généralement, la force contre-électromotrice est spécifiée comme mesure entre deux phases pour la vitesse nominale du moteur ou pour 1 000 tr/min. Si la valeur n'est pas disponible pour une vitesse de moteur de 1 000 tr/min, calculer la valeur correcte comme suit : par exemple, si la force contre-électromotrice à 1 800 tr/min est de 320 V, la FCEM à 1 000 tr/min se calcule comme suit : FCEM = (tension / tr/min) * 1 000 = (320/1 800) * 1 000 = 178.

   - Programmer cette valeur au paramétre 1-40 FCEM à 1000 tr/min.

<span id="page-39"></span>

##### Test de fonctionnement du moteur

1. Démarrer le moteur à vitesse faible (100 à 200 tr/ min). Si le moteur ne tourne pas, vérifier l'installation, la programmation générale et les données de moteur.

### 5.4.3 Adaptation automatique au moteur (AMA)

Pour optimiser la compatibilité entre le variateur de fréquence et le moteur en mode VVC<sup>+</sup> , lancer l'AMA.

##### Parking

Cette fonction est recommandée pour les applications où le moteur tourne à faible vitesse (p. ex. le moulinet dans les applications de ventilateur). Le Paramétre 2-06 Courant de parking et le paramétre 2-07 Temps de parking peuvent être ajustés. Augmenter le réglage d'usine de ces paramètres pour les applications à forte inertie.

Démarrer le moteur à vitesse nominale. Si l'application ne fonctionne pas bien, vérifier les réglages PM VVC<sup>+</sup> . Le Tableau 5.13 donne des recommandations en fonction des applications.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Application</strong></th><th><strong>Réglages</strong></th></tr>
<tr><td>Applications à faible inertie<br>Icharge/Imoteur &lt; 5</td><td><strong>•</strong> <sup>Multiplier la valeur du</sup><br>paramétre 1-17 Const. temps de ﬁltre tension par un facteur compris entre 5 et 10.<br><strong>•</strong> <sup>Réduire la valeur du</sup><br>paramétre 1-14 Amort. facteur gain.<br><strong>•</strong> <sup>Réduire la valeur (&lt; 100 %) du</sup> paramétre 1-66 Courant min. à faible vitesse.</td></tr>
<tr><td>Applications à inertie moyenne<br>50 &gt; Icharge/Imoteur &gt; 5</td><td>Conserver les valeurs calculées.</td></tr>
<tr><td>Applications à forte inertie Icharge/Imoteur &gt; 50</td><td>Augmenter les valeurs du<br>paramétre 1-14 Amort. facteur gain, du paramétre 1-15 Const. temps de ﬁltre faible vitesse et du<br>paramétre 1-16 Const. temps de ﬁltre vitesse élevée.</td></tr>
<tr><td>Charge élevée à basse vitesse<br>&lt; 30 % (vitesse nominale)</td><td>Augmenter la valeur du<br>paramétre 1-17 Const. temps de ﬁltre tension.<br>Augmenter la valeur du<br>paramétre 1-66 Courant min. à faible vitesse (s'il est &gt; 100 % trop longtemps, cela peut provoquer une surchauﬀe du moteur).</td></tr>
</table>
</div>

**Tableau 5.13 Recommandations en fonction des applications**

Si le moteur commence à osciller à une certaine vitesse, augmenter le paramétre 1-14 Amort. facteur gain. Augmenter la valeur par petits incréments.

- Le variateur de fréquence construit un modèle mathématique du moteur pour la régulation du courant de sortie du moteur, ce qui améliore sa performance.

- Il est parfois impossible d'effectuer une version complète du test sur certains moteurs. Dans ce cas, sélectionner [2] AMA activée réduite au paramétre 1-29 Adaptation auto. au moteur (AMA).

- Si des avertissements ou des alarmes se produisent, consulter le chapitre 8.4 Liste des avertissements et alarmes.

- Pour de meilleurs résultats, exécuter cette procédure sur un moteur froid.

##### Pour lancer une AMA à l'aide du LCP

1. Selon le réglage du paramètre par défaut, connecter les bornes 13 et 27 avant de lancer une AMA.

2. Entrer dans le menu principal.

3. Naviguer jusqu'au groupe de paramètres 1-** Load and Motor.

4. Appuyer sur [OK].

5. Régler les paramètres du moteur à l'aide des données de la plaque signalétique pour le groupe de paramètres 1-2* Motor Data.

6. Définir la longueur du câble moteur dans le paramétre 1-42 Longueur câble moteur.

7. Aller au paramétre 1-29 Adaptation auto. au moteur (AMA).

8. Appuyer sur [OK].

9. Sélectionner [1] AMA activée compl.

10. Appuyer sur [OK].

11. Le test s’effectue automatiquement, puis un message indique la fin du test.

En fonction de la puissance, l'AMA peut prendre 3 à 10 minutes.

**AVIS!**

**La fonction AMA ne démarre pas le moteur et ne l'endommage pas.**

Le couple de démarrage peut être réglé au paramétre 1-66 Courant min. à faible vitesse. 100 % fournit un couple de démarrage égal au couple nominal.

<span id="page-40"></span>

## 5.5 Contrôle de la rotation du moteur

Avant de faire fonctionner le variateur de fréquence, vérifier la rotation du moteur.

1. Appuyer sur [Hand On].

2. Appuyer sur [▲] pour définir une référence de vitesse positive.

3. Vérifier que la vitesse affichée est positive.

4. Vérifier que le câblage entre le variateur de fréquence et le moteur est correct.

5. Vérifier que le sens de marche du moteur correspond au réglage du paramétre 1-06 Sens horaire.

   - 5a Lorsque le paramétre 1-06 Sens horaire est réglé sur [0] Normal (sens horaire par défaut) :

      - a. Vérifier que le moteur tourne dans le sens horaire.

      - b. Vérifier que la flèche de direction du LCP est dans le sens horaire.

   - 5b Lorsque le paramétre 1-06 Sens horaire est réglé sur [1] Inverse (sens antihoraire) :

      - a. Vérifier que le moteur tourne en sens antihoraire.

      - b. Vérifier que la flèche de direction du LCP est dans le sens antihoraire.

## 5.6 Contrôle de la rotation du codeur

Vérifier la rotation du codeur seulement si le signal de retour du codeur est utilisé.

**AVIS!**

#### RETOUR NÉGATIF

**Si le signal de retour est négatif, le raccordement du codeur est erroné. Utiliser le paramétre 5-71 Sens cod.born.32 33 pour inverser le sens ou échanger les câbles du codeur.**

## 5.7 Test de commande locale

1. Appuyer sur [Hand On] pour envoyer un ordre de démarrage local au variateur de fréquence.

2. Faire accélérer le variateur de fréquence jusqu'à sa vitesse maximum en appuyant sur [▲]. En déplaçant le curseur à gauche de la virgule, il est possible de modifier plus rapidement l'entrée.

3. Noter tout problème d'accélération.

4. Appuyer sur [Off]. Noter tout problème de décélération. En cas de problème d'accélération ou de décélération, se reporter au chapitre 8.5 Dépannage. Voir le chapitre 8.2 Types d'avertissement et d'alarme à propos de la réinitialisation du variateur de fréquence après un déclenchement.

## 5.8 Démarrage du système

La procédure décrite dans cette partie exige que le câblage d’installation et la programmation de l’application soient terminés. La procédure suivante est recommandée une fois la configuration de l’application terminée.

   1. Appuyer sur [Auto On].

   2. Appliquer un ordre de marche externe.

   3. Ajuster la référence de la vitesse dans la plage de vitesse.

   4. Arrêter l’ordre de marche externe.

1. Sélectionner [0] Boucle ouverte vitesse au paramétre 1-00 Mode Config.

2. Sélectionner [1] Codeur 24 V au paramétre 7-00 PID vit.source ret.

3. Appuyer sur [Hand On].

4. Appuyer sur [▲] pour définir une référence de vitesse positive (paramétre 1-06 Sens horaire sur [0] Normal).

5. Vérifier les niveaux sonore et de vibration du moteur afin de garantir que le système fonctionne comme prévu.

Si des avertissements ou des alarmes se produisent, voir le chapitre 8.2 Types d'avertissement et d'alarme à propos de la réinitialisation du variateur de fréquence après un déclenchement.

5. Vérifier dans le paramétre 16-57 Feedback [RPM] que le signal de retour est positif.

<span id="page-41"></span>

## 5.9 Module de mémoire

Le VLT<sup>®</sup> Memory Module MCM est un petit dispositif de mémoire contenant des données telles que :

- Micrologiciel pour le variateur de fréquence (n'inclut pas le micrologiciel pour la communication sur la carte de commande).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Paramétre 31-40 Memory Module Function</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[3] Allow Both Download and Upload</td><td>Si cette option est sélectionnée, le variateur de fréquence télécharge d'abord les données du module de mémoire, puis charge les données du variateur de fréquence vers le module de mémoire.</td></tr>
</table>
</div>

- Fichier PUD.

- Fichier SIVP.

**Tableau 5.15 Description du Paramétre 31-40 Memory Module Function**

- Fichier de paramètres.

Le VLT<sup>®</sup> Memory Module MCM est un accessoire. Le variateur de fréquence est fourni sans module de mémoire installé en usine. Un nouveau module de mémoire peut être commandé à l'aide des références suivantes.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Description</strong></th><th><strong>Référence</strong></th></tr>
<tr><td>VLT<sup>®</sup> Memory Module MCM 102</td><td>132B0359</td></tr>
<tr><td>VLT<sup>®</sup> Memory Module MCM 103</td><td>132B0466</td></tr>
</table>
</div>

**Tableau 5.14 Référence**

Chaque module de mémoire a un numéro de série unique qui ne peut être modifié.

**AVIS!**

**Le VLT**<sup>®</sup> **Memory Module MCM peut être utilisé sur le variateur de fréquence avec la version de micrologiciel 1.5 et les versions supérieures.**

Sélectionner les options adéquates pour le paramétre 31-40 Memory Module Function avant de procéder à la configuration à l'aide du module de mémoire.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Paramétre 31-40 Memory Module Function</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0] Disabled</td><td>La fonction de téléchargement ou de chargement de données est désactivée.</td></tr>
<tr><td>*[1] Only Allow Download</td><td>Autoriser uniquement le téléchar-gement de données à partir du module de mémoire vers le variateur de fréquence. Il s'agit du réglage par défaut du<br>paramétre 31-40 Memory Module Function.</td></tr>
<tr><td>[2] Only Allow Upload</td><td>Autoriser uniquement le chargement de données à partir du variateur de fréquence vers le module de mémoire.</td></tr>
</table>
</div>

**AVIS!**

##### ÉVITER TOUT ÉCRASEMENT INVOLONTAIRE

**Le réglage par défaut du paramétre 31-40 Memory Module Function est [1] Only Allow Download. En cas de mise à jour, par exemple lors de la mise à jour du micrologiciel par le MCT 10 en utilisant un fichier OSS, lors de la mise à jour d'un paramètre via le LCP ou un bus, lors de la réinitialisation de paramètres via le paramétre 14-22 Mod. exploitation ou lors d'une réinitialisation manuelle du variateur de fréquence, les données mises à jour seront perdues après un nouveau cycle de mise hors/sous tensions, car le variateur de fréquence télécharge à nouveau les données du module de mémoire.**

   - **Après que les données ont été téléchargées du module de mémoire vers le variateur de fréquence, sélectionner [0] Disabled ou [2] Only Allow Upload au paramétre 31-40 Memory Module Function avant le nouveau cycle de mise hors/sous tension.**

- 5.9.1 Synchronisation des données du variateur de fréquence avec un nouveau module de mémoire (créer une sauvegarde du variateur)

   1. Brancher un nouveau module de mémoire vide dans le variateur de fréquence.

   2. Sélectionner [2] Only Allow Upload ou [3] Allow Both Download and Upload au paramétre 31-40 Memory Module Function.

   3. Mettre le variateur de fréquence sous tension.

   4. Attendre que la synchronisation soit terminée. Se reporter au chapitre 5.9.7 Transfert des performances et indications pour vérifier les indications de transfert sur le variateur de fréquence.

<span id="page-42"></span>

**AVIS!**

**Pour éviter tout écrasement involontaire des données dans le module de mémoire, penser à ajuster le réglage du paramétre 31-40 Memory Module Function avant le cycle de mise hors/sous tension suivant en fonction des différentes fins d'exploitation.**

### 5.9.2 Copier des données vers un autre variateur de fréquence

1. Veiller à ce que les données requises soient chargées vers le module de mémoire (se reporter au chapitre 5.9.1 Synchronisation des données du variateur de fréquence avec un nouveau module de mémoire (créer une sauvegarde du variateur)).

2. Débrancher le module de mémoire et le brancher dans un nouveau variateur de fréquence.

3. Veiller à ce que [1] Only Allow Download ou [3] Allow Both Download and Upload soit sélectionné au paramétre 31-40 Memory Module Function sur le nouveau variateur de fréquence.

4. Mettre le nouveau variateur de fréquence sous tension.

5. Attendre la fin du téléchargement et du transfert des données. Se reporter au chapitre 5.9.7 Transfert des performances et indications pour vérifier les indications de transfert sur le variateur de fréquence.

**AVIS!**

**Pour éviter tout écrasement involontaire des données dans le module de mémoire, penser à ajuster le réglage du paramétre 31-40 Memory Module Function avant le cycle de mise hors/sous tension suivant en fonction des différentes fins d'exploitation.**

### 5.9.3 Copier des données vers plusieurs variateurs de fréquence

Si plusieurs variateurs de fréquence ont la même tension/ puissance, les informations d'un variateur de fréquence peuvent être transférées aux autres via un module de mémoire.

1. Respecter la procédure décrite au chapitre 5.9.1 Synchronisation des données du variateur de fréquence avec un nouveau module de mémoire (créer une sauvegarde du variateur) pour charger les données d'un variateur de fréquence vers un module de mémoire.

3. Débrancher le module de mémoire et le brancher dans un nouveau variateur de fréquence.

4. Mettre le nouveau variateur de fréquence sous tension.

5. Attendre la fin du téléchargement et du transfert des données. Se reporter au chapitre 5.9.7 Transfert des performances et indications pour vérifier les indications de transfert sur le variateur de fréquence.

6. Répéter les étapes 3 à 5 pour le variateur de fréquence suivant.

**AVIS!**

**Les données peuvent également être téléchargées vers le module de mémoire à partir d'un PC via le VLT**<sup>®</sup> **Memory Module Programmer.**

**AVIS!**

**Si un module de mémoire vide est branché dans un des variateurs de fréquence à des fins de sauvegarde des données, ajuster les réglages du paramétre 31-40 Memory Module Function sur [2] Only Allow Upload ou [3] Allow Both Download and Upload avant le cycle de mise hors/ sous tension suivant.**

### 5.9.4 Transfert des informations du micrologiciel

Si deux variateurs de fréquence ont la même tension et la même puissance, les informations du micrologiciel peuvent être transférées d'un variateur de fréquence à un autre.

1. Respecter la procédure décrite au chapitre 5.9.1 Synchronisation des données du variateur de fréquence avec un nouveau module de mémoire (créer une sauvegarde du variateur) pour charger les données de micrologiciel d'un variateur de fréquence vers un module de mémoire.

2. Respecter la procédure décrite au chapitre 5.9.2 Copier des données vers un autre variateur de fréquence pour transférer les informations de micrologiciel vers un autre variateur de fréquence de même tension et de même puissance.

**AVIS!**

**Les informations du micrologiciel peuvent également être téléchargées vers le module de mémoire à partir d'un PC via le VLT**<sup>®</sup> **Memory Module Programmer.**

2. Pour éviter tout chargement involontaire de données vers le module de mémoire maître, veiller à ce que [1] Only Allow Download soit sélectionné au paramétre 31-40 Memory Module Function sur les autres variateurs de fréquence.

<span id="page-43"></span>

### 5.9.5 Sauvergarder des modifications de paramètres vers un module de mémoire

1. Brancher un nouveau module de mémoire ou un module de mémoire formaté dans le variateur de fréquence.

2. Sélectionner [2] Only Allow Upload ou [3] Allow Both Download and Upload au paramétre 31-40 Memory Module Function.

3. Mettre le variateur de fréquence sous tension.

4. Attendre que la synchronisation soit terminée. Se reporter au chapitre 5.9.7 Transfert des performances et indications pour vérifier les indications de transfert sur le variateur de fréquence.

5. Toute modification des réglages de paramètres est automatiquement synchronisée vers le module de mémoire.

### 5.9.7 Transfert des performances et indications

Le temps nécessaire au transfert de différentes données entre le variateur de fréquence et le module de mémoire varie, consulter le Tableau 5.16.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Fichier de données</strong></th><th><strong>Temps</strong></th></tr>
<tr><td>Fichier du microlo-giciel</td><td><strong>•</strong> <sup>Il faut environ 2 minutes pour charger</sup> des données du variateur de fréquence vers le module de mémoire.<br><strong>•</strong> <sup>Il faut environ 6 minutes pour</sup> télécharger des données du module de mémoire vers le variateur de fréquence.</td></tr>
<tr><td>Fichier SIVP</td><td>Environ 10 s.</td></tr>
<tr><td>Fichier de paramètres<sup>1)</sup></td><td>Environ 5 s.</td></tr>
</table>
</div>

**Tableau 5.16 Transfert de performances**

### 5.9.6 Effaçage de données

Le module de mémoire peut être formaté en réglant le paramétre 31-43 Erase_MM sans effectuer un nouveau cycle de mise hors/sous tension.

1. S'assurer que le module de mémoire est installé dans le variateur de fréquence.

2. Sélectionner [1] Erase MM au paramétre 31-43 Erase_MM.

3. Tous les fichiers du module de mémoire sont effacés.

4. Le réglage du Paramétre 31-43 Erase_MM revient sur [0] No function.

1) Si un paramètre est modifié dans le variateur de fréquence, attendre au moins 5 s avant la mise hors tension pour charger le paramètre mis à jour.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Fichier de données</strong></th><th colspan="3"><strong>Indications</strong></th></tr>
<tr><td><strong>GLCP</strong></td><td><strong>NLCP</strong></td><td><strong>Voyant<sup>1)</sup></strong></td></tr>
<tr><td>Fichier<br>de microlo-giciel</td><td rowspan="2">« Synchronisation avec module de mémoire » s'aﬃche pendant le transfert.</td><td rowspan="3">Aucun texte.</td><td rowspan="2">Le voyant clignote lentement pendant le transfert.</td></tr>
<tr><td>Fichier SIVP</td></tr>
<tr><td>Fichier<br>de paramètres</td><td>Aucun texte.</td><td>Le voyant ne clignote pas.</td></tr>
</table>
</div>

**Tableau 5.17 Indications de transfert**

1) Le voyant On est sur le LCP. Se reporter au chapitre 5.3.1 Panneau de commande local numérique (NLCP) et au chapitre 5.3.5 Panneau de commande local graphique (GLCP) pour la position et les fonctions du voyant On.

### 5.9.8 Activer le convertisseur PROFIBUS

Le VLT<sup>®</sup> Memory Module MCM 103 fonctionne comme une combinaison de module de mémoire et de module d'activation pour activer la fonction du convertisseur PROFIBUS dans le micrologiciel. Le VLT<sup>®</sup> Memory Module MCM 103 contient un fichier PBconver.MME, qui est associé au numéro de série individuel du module de mémoire. Le fichier PBconver.MME est la clé pour activer la fonction du convertisseur PROFIBUS.

Pour activer le convertisseur PROFIBUS, choisir la version au paramétre 14-70 Compatibility Selections.

<span id="page-44"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Paramétre 14-70 Compatibility Selections</strong></th><th><strong>Description</strong></th></tr>
<tr><td>*[0] No Function</td><td>La sélection de la fonction de compatibilité est désactivée.</td></tr>
<tr><td>[12] VLT2800 3M</td><td>Sélectionner le mode de compatibilité VLT2800 3M pour le variateur de fréquence.</td></tr>
<tr><td>[13] VLT2800 3M incl. MAV</td><td>Sélectionner le mode de compatibilité VLT2800 3M incl. MAV pour le variateur de fréquence.</td></tr>
<tr><td>[14] VLT2800 12M</td><td>Sélectionner le mode de compatibilité VLT2800 12M pour le variateur de fréquence.</td></tr>
<tr><td>[15] VLT2800 12M incl. MAV</td><td>Sélectionner le mode de compatibilité VLT2800 12M incl. MAV pour le variateur de fréquence.</td></tr>
</table>
</div>

**Tableau 5.18 Description du paramétre 14-70 Compatibility Selections**

##### Activer le convertisseur PROFIBUS via les réglages des paramètres

1. Sélectionner [1] Enabled au paramétre 31-47 Time Limit Function.

2. Sélectionner [12] VLT 2800 3M ou [14] VLT 2800 12M au paramétre 14-70 Compatibility Selections.

3. Procéder à un cycle de mise hors/sous tension pour démarrer le variateur de fréquence conformément au numéro et au mode d'identification du VLT<sup>®</sup> 2800 PROFIBUS.

4. Le Paramétre 31-48 Time Limit Remaining Time commence le compte à rebours après le cycle de mise hors/sous tension et indique le temps d'utilisation restant.

Au bout de 720 heures de fonctionnement, le variateur de fréquence émet un avertissement. Le convertisseur PROFIBUS fonctionne toujours. Lorsque le compteur de temps du paramétre 31-48 Time Limit Remaining Time atteint 0, le variateur de fréquence émet une alarme verrouillée lors de la commande de démarrage suivante.

##### Activer le convertisseur PROFIBUS via le VLT<sup>®</sup> Memory Module MCM 103

1. Brancher le module de mémoire dans le variateur de fréquence.

2. Sélectionner [12] VLT 2800 3M ou [14] VLT 2800 12M au paramétre 14-70 Compatibility Selections.

3. Procéder à un cycle de mise hors/sous tension pour démarrer le variateur de fréquence conformément au numéro et au mode d'identification du VLT<sup>®</sup> 2800 PROFIBUS.

**AVIS!**

**Pour que le VLT**<sup>®</sup> **Memory Module MCM 103 fonctionne comme convertisseur PROFIBUS, le paramétre 31-40 Memory Module Function ne doit pas être réglé sur [0] Disabled.**

Il est possible d'activer le convertisseur PROFIBUS sans le VLT<sup>®</sup> Memory Module MCM 103 pour une durée limitée. Avant la fin de cette durée, brancher un VLT<sup>®</sup> Memory Module MCM 103 pour maintenir la fonction de convertisseur PROFIBUS.

<span id="page-45"></span>
