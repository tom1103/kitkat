# 3 Programmation

## 3.1 Utilisation du panneau de commande local

Le variateur de fréquence prend en charge le panneau de commande local numérique (NLCP), le panneau de commande local graphique (GLCP) et le couvercle aveugle. Cette section décrit comment utiliser le NLCP et le GLCP.

**AVIS!**

**Le variateur de fréquence peut être programmé à partir d'un ordinateur dans le Logiciel de programmation MCT 10 via un port de communication RS485 ou USB. Ce logiciel peut être commandé à l'aide de la référence 130B1000 ou téléchargé sur le site Internet de Danfoss : [www.danfoss.com/BusinessAreas/DrivesSolutions/software-](http://www.danfoss.com/BusinessAreas/DrivesSolutions/softwaredownload) **[download.](http://www.danfoss.com/BusinessAreas/DrivesSolutions/softwaredownload)**

### 3.1.1 Panneau de commande local numérique (LCP)

Le panneau de commande local numérique (NLCP) est divisé en 4 sections fonctionnelles.

- A. Afficheur numérique.

![](_img/p0016-11.png){width=308px}

**Illustration 3.1 Vue du NLCP**

- B. Touche Menu.

- C. Touches de navigation et voyants (LED).

- D. Touches d'exploitation et voyants (LED).

#### A. Afficheur numérique

L'écran LCD est rétroéclairé et comprend une ligne numérique. Toutes les données sont affichées sur le NLCP.

- Le numéro de process montre le process actif et le process modifié. Lorsque le même process est à la fois actif et modifié, seul le numéro de ce process apparaît (réglage

- 1 d'usine). Lorsque les process diffèrent, les deux numéros apparaissent à l'écran (p. ex. process 12). Le numéro qui clignote indique le process modifié.

![](_img/p0016-19.png){width=313px}

**Tableau 3.1 Légende de l'Illustration 3.1, Section A**

![](_img/p0016-21.png){width=157px}

**Illustration 3.2 Affichage**

<span id="page-17"></span>

#### B. Touche Menu

Appuyer sur la touche [Menu] pour alterner entre état, menu rapide et menu principal.

#### C. Touches de navigation et voyants (LED)

||**Voyant**|**Couleu**<br>**r**|**Fonction**|
|---|---|---|---|
|6|On|Vert|Le voyant On s'allume lorsque le<br>variateur de fréquence est alimenté par<br>la tension secteur, par une borne du<br>circuit CC ou par une alimentation 24<br>V externe.|
|7|Warn|Jaune|Lorsque des conditions d'avertissement<br>sont présentes, le voyant jaune Warn.<br>s'allume et un texte apparaît dans la<br>zone d'affichage pour signaler le<br>problème.|
||||Une condition de panne entraîne le|
|8|Alarm|Rouge|clignotement du voyant d'alarme rouge<br>et un message s'affiche.|

**Tableau 3.2 Légende de l'Illustration 3.1, Voyants (LED)**

![](_img/p0017-08.png){width=313px}

**Tableau 3.3 Légende de l'Illustration 3.1, Touches de navigation**

#### D. Touches d'exploitation et voyants (LED)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th><strong>Touche</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>13</td><td>Hand On</td><td>Démarre le variateur de fréquence en commande locale.<br><strong>•</strong> <sup>Un signal d'arrêt externe via une entrée de</sup> commande ou la communication série annule la commande locale (Hand on).</td></tr>
<tr><td>14</td><td>Oﬀ/Reset</td><td>Arrête le moteur mais ne coupe pas l'alimen-tation du variateur de fréquence, ou réinitialise le variateur de fréquence manuellement après qu'une panne a été corrigée.</td></tr>
</table>
</div>

![](_img/p0017-12.png){width=313px}

**Tableau 3.4 Légende de l'Illustration 3.1, Section D**

**AVERTISSEMENT**

#### DANGER ÉLECTRIQUE

**Même après l'activation de la touche [Off/Reset], une tension est présente aux bornes du variateur de fréquence. La touche [Off/Reset] ne déconnecte pas le variateur de fréquence du secteur. Tout contact avec les parties sous tension peut entraîner le décès ou des blessures graves.**

- **Ne toucher aucune pièce sous tension.**

### 3.1.2 Fonction de la touche droite du NLCP

Appuyer sur [►] pour modifier l'un des 4 chiffres sur l'écran individuellement. Lorsque la touche [►] est activée une fois, le curseur se déplace sur le premier chiffre et le chiffre commence à clignoter comme indiqué sur l'Illustration 3.3. Appuyer sur [▲] et [▼] pour changer la valeur. Appuyer sur [►] ne change pas la valeur des chiffres et ne déplace pas la virgule.

![](_img/p0017-20.png){width=110px}

**Illustration 3.3 Fonction de la touche droite**

<span id="page-18"></span>

[►] peut aussi servir à se déplacer entre les groupes de paramètres. Dans le menu principal, appuyer sur [►] pour accéder au premier paramètre dans le groupe de paramètres suivant (par exemple, pour passer de paramétre 0-03 Regional Settings [0] International à paramétre 1-00 Configuration Mode [0] Boucle ouverte).

**AVIS!**

**Pendant le démarrage, le NLCP affiche le message LCP ON. Lorsque ce message n'apparaît plus, le variateur de fréquence est prêt à fonctionner. L'ajout ou le retrait d'options peut prolonger le temps du démarrage.**

### 3.1.3 Menu rapide du NLCP

Le menu rapide permet d'accéder facilement aux paramètres les plus fréquemment utilisés.

1. Pour entrer dans le Menu rapide, appuyer sur la touche [Menu] jusqu'à ce que l'indicateur à l'écran se place au-dessus de Quick Menu.

2. Appuyer sur [▲] [▼] pour sélectionner QM1 ou QM2, puis appuyer sur [OK].

3. Appuyer sur [▲] [▼] pour se déplacer d'un paramètre à l'autre dans le menu rapide.

4. Appuyer sur [OK] pour sélectionner un paramètre.

5. Appuyer sur [▲] [▼] pour modifier la valeur de réglage d'un paramètre.

6. Appuyer sur [OK] pour accepter la modification.

7. Pour quitter, appuyer sur [Back] deux fois (ou 3 fois depuis QM2 et QM3) pour accéder à Status ou appuyer sur [Menu] une fois pour accéder au menu principal.

<span id="page-19"></span>

######

![](_img/p0019-04.png){width=602px}

<span id="page-20"></span>

### 3.1.4 Menu principal du NLCP

Le menu principal permet d'accéder à l'ensemble des paramètres.

1. Pour entrer dans le menu principal, appuyer sur [Menu] jusqu'à ce que l'indicateur à l'écran se place au-dessus de Main Menu.

2. [▲] [▼] : parcourir les groupes de paramètres.

3. Appuyer sur [OK] pour sélectionner un groupe de paramètres.

4. [▲] [▼] : se déplacer entre les paramètres d'un groupe spécifique.

5. Appuyer sur [OK] pour sélectionner le paramètre.

6. [►] et [▲] [▼] : régler/modifier la valeur du paramètre.

7. Appuyer sur [OK] pour accepter la valeur.

8. Pour quitter, appuyer sur [Back] deux fois (ou 3 fois pour les paramètres de tableau) pour accéder au Menu principal ou appuyer sur [Menu] une fois pour accéder à État.

Voir l'Illustration 3.5, l'Illustration 3.6 et l'Illustration 3.7 pour savoir comment modifier la valeur des paramètres continus, énumérés et de tableau respectivement. Les actions représentées sur les illustrations sont décrites dans le Tableau 3.5, le Tableau 3.6 et le Tableau 3.7.

![](_img/p0020-14.png){width=305px}

**Illustration 3.5 Interactions dans Main Menu - Paramètres continus**

<span id="page-21"></span>

![](_img/p0021-03.png){width=313px}

**Tableau 3.5 Modification des valeurs dans les paramètres continus**

Pour les paramètres énumérés, l'interaction est similaire mais la valeur du paramètre est indiquée entre crochets à cause de la limitation des chiffres (4 grands chiffres) sur le NLCP et la valeur énumérée peut dépasser 99. Lorsque la valeur énumérée est supérieure à 99, le LCP peut seulement afficher le premier crochet.

![](_img/p0021-06.png){width=308px}

![](_img/p0021-07.png){width=313px}

**Tableau 3.6 Modification des valeurs dans les paramètres énumérées**

Les paramètres de tableau fonctionnent de la manière suivante :

![](_img/p0021-10.png){width=303px}

**Illustration 3.7 Interactions dans Main Menu - Paramètres de tableau**

**Illustration 3.6 Interactions dans Main Menu - Paramètres énumérés**

<span id="page-22"></span>

![](_img/p0022-03.png){width=646px}

*Tableau 3.7 Modification des valeurs dans les paramètres de*

- B. Touches de menu de l'affichage

**Illustration 3.8 Panneau de commande local graphique (GLCP)**

- C. Touches de navigation et voyants (LED)

- D. Touches d'exploitation et reset

#### A. Zone d'affichage

La zone d'affichage est activée lorsque le variateur de fréquence est alimenté par la tension secteur, par une borne du circuit CC ou par une alimentation 24 V CC externe.

L'information affichée sur le LCP peut être personnalisée pour les applications de l'utilisateur. Sélectionner les options dans le Menu rapide Q3-13 Régl. affichage.

|**Affichage**|**Numéro de paramètre**|**Réglage par défaut**|
|---|---|---|
|1|0-20|[1602] Réf. %|
|2|0-21|[1614] Courant moteur|
|3|0-22|[1610] Puissance moteur<br>[kW]|
|4|0-23|[1613] Fréquence moteur|
|5|0-24|[1502] Compteur kWh|

**Tableau 3.8 Légende de l'Illustration 3.8, Zone d'affichage**

#### B. Touches de menu de l'affichage

Les touches de menu permettent d'accéder aux menus, de configurer des paramètres, de naviguer parmi les modes d'affichage d'état en fonctionnement normal et de visualiser des données de la mémoire des défauts.

<span id="page-23"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th><strong>Touche</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>6</td><td>Status</td><td>Indique les informations d'exploitation.</td></tr>
<tr><td>7</td><td>Quick Menu</td><td>Permet d'accéder aux paramètres de programmation pour des instructions de conﬁguration initiale et de nombreuses instructions détaillées pour l'application.</td></tr>
<tr><td>8</td><td>Main Menu</td><td><sup>Permet d'accéder à tous les paramètres de</sup> programmation.</td></tr>
<tr><td>9</td><td>Alarm Log</td><td>Aﬃche une liste des avertissements actuels, les 10 dernières alarmes et le journal de maintenance.</td></tr>
</table>
</div>

**Tableau 3.9 Légende de l'Illustration 3.8, Touches de menu de l'affichage**

#### C. Touches de navigation et voyants (LED)

Les touches de navigation servent à programmer des fonctions et à déplacer le curseur à l'écran. Elles peuvent aussi permettre de commander la vitesse en mode local. Trois voyants d'état du variateur de fréquence se trouvent également dans cette zone.

||**Touche**|**Fonction**|
|---|---|---|
|10|Back|Renvoie à l'étape ou à la liste du niveau<br>précédent de la structure de menu.|
|11|Cancel|Annule la dernière modification ou<br>commande tant que le mode d'affichage n'a<br>pas été modifié.|
|12|Info|Utiliser pour lire une définition de la fonction<br>affichée.|
|13|Touches de<br>navigation|Utiliser les 4 touches de navigation pour se<br>déplacer entre les options du menu.|
|14|OK|Appuyer sur OK pour accéder aux groupes<br>de paramètres ou pour activer un choix.|

**Tableau 3.10 Légende de l'Illustration 3.8, Touches de navigation**

||**Voyant**|**Couleur**|**Fonction**|
|---|---|---|---|
|15|On|Vert|Le voyant On s'allume lorsque le<br>variateur de fréquence est<br>alimenté par la tension secteur, par<br>une borne du circuit CC ou par<br>une alimentation 24 V externe.|
|16|Warn|Jaune|Lorsque des conditions d'avertis-<br>sement sont présentes, le voyant<br>jaune Warn. s'allume et un texte<br>apparaît dans la zone d'affichage<br>pour signaler le problème.|
|17|Alarm|Rouge|Une condition de panne entraîne<br>le clignotement du voyant<br>d'alarme rouge et un message<br>s'affiche.|

#### D. Touches d'exploitation et reset

Les touches d'exploitation se trouvent en bas du LCP.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th><strong>Touche</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>18</td><td>Hand On</td><td>Démarre le variateur de fréquence en mode Hand On.<br><strong>•</strong> Un signal d'arrêt externe via une entrée de commande ou la communication série annule la commande locale (Hand on).</td></tr>
<tr><td>19</td><td>Oﬀ</td><td>Arrête le moteur mais ne coupe pas la tension appliquée au variateur de fréquence.</td></tr>
<tr><td>20</td><td>Auto On</td><td>Met le système en mode d'exploitation à distance.<br><strong>•</strong> <sup>Répond à un ordre de démarrage externe</sup> via des bornes de commande ou la communication série.</td></tr>
<tr><td>21</td><td>Reset</td><td>Réinitialise le variateur de fréquence manuel-lement après qu'une panne a été corrigée.</td></tr>
</table>
</div>

**Tableau 3.12 Légende de l'Illustration 3.8, Touches d'exploitation et reset**

**AVIS!**

**Pour ajuster le contraste de l'affichage, appuyer sur [Status] et sur les touches [** ▲ **]/[** ▼ **].**

### 3.1.6 Réglage des paramètres

La réalisation d'une programmation correcte des applications nécessite souvent de régler des fonctions dans plusieurs paramètres connexes. Les détails des paramètres sont indiqués au chapitre 4 Description des paramètres.

Les données de programmation sont enregistrées en interne sur le variateur de fréquence.

- Pour la sauvegarde, charger les données dans la mémoire du LCP.

- Pour télécharger des données vers un autre variateur de fréquence, connecter le LCP à cette unité et télécharger les réglages enregistrés.

- La restauration des réglages d'usine par défaut ne modifie pas les données stockées dans la mémoire du LCP.

**Tableau 3.11 Légende de l'Illustration 3.8, Voyants (LED)**

<span id="page-24"></span>

### 3.1.7 Modification des réglages des paramètres à l'aide du GLCP

Accéder aux réglages des paramètres et les modifier à partir de Quick Menu ou de Main Menu. Quick Menu permet uniquement d'accéder à un nombre limité de paramètres.

1. Appuyer sur [Quick Menu] ou [Main Menu] sur le LCP.

2. Appuyer sur [▲] [▼] pour se déplacer dans les groupes de paramètres et sur [OK] pour sélectionner un groupe de paramètres.

3. Appuyer sur [▲] [▼] pour se déplacer entre les paramètres et sur [OK] pour sélectionner un paramètre.

4. Appuyer sur [▲] [▼] pour modifier la valeur de réglage d'un paramètre.

5. Appuyer sur [◄] [►] pour changer de chiffre quand un paramètre décimal est en cours de modification.

6. Appuyer sur [OK] pour accepter la modification.

7. Appuyer deux fois sur [Back] pour entrer dans Status, ou appuyer sur [Main Menu] une fois pour accéder au menu principal.

#### Afficher les modifications

Quick Menu Q5 - Changes Made répertorie tous les paramètres modifiés par rapport aux réglages d'usine.

- La liste indique uniquement les paramètres qui ont été modifiés dans la modification en cours.

- Les paramètres restaurés aux valeurs par défaut ne sont pas répertoriés.

- Le message Vide indique qu'aucun paramètre n'a été modifié.

### 3.1.9 Restauration des réglages par défaut à l'aide du LCP

**AVIS!**

**Risque de perte de la programmation, des données moteur, de la localisation et des dossiers de surveillance lors de la restauration des réglages par défaut. Pour réaliser une sauvegarde, charger les données vers le LCP avant l'initialisation.**

Pour restaurer les paramètres par défaut, initialiser le variateur de fréquence. L'initialisation peut se faire via le paramétre 14-22 Operation Mode (recommandé) ou manuellement. L'initialisation ne réinitialise pas les réglages du paramétre 1-06 Clockwise Direction.

- L'initialisation à l'aide du paramétre 14-22 Operation Mode ne réinitialise pas les réglages du variateur de fréquence tels que les heures de fonctionnement, les sélections de communication série, le journal des pannes, le journal des alarmes et les autres fonctions de surveillance.

- L'initialisation manuelle efface toutes les données du moteur, de programmation, de localisation et de surveillance et restaure les réglages d'usine par défaut.

#### Procédure d'initialisation recommandée, via le

#### paramétre 14-22 Operation Mode

1. Sélectionner le paramétre 14-22 Operation Mode puis appuyer sur [OK].

2. Sélectionner [2] Initialisation puis appuyer sur [OK].

3. Mettre l'unité hors tension et attendre que l'affichage s'éteigne.

4. Mettre l'unité sous tension.

### 3.1.8 Chargement/téléchargement des données depuis/vers le GLCP

1. Appuyer sur [Off] pour arrêter le moteur avant de charger ou télécharger des données.

2. Appuyer sur [Main Menu] paramétre 0-50 LCP Copy puis sur [OK].

3. Sélectionner [1] Ecrit.PAR. LCP pour charger les données vers le LCP ou [2] Lect.PAR.LCP pour télécharger les données depuis le LCP.

4. Appuyer sur [OK]. Une barre de progression indique l'avancement du chargement ou du téléchargement.

5. Appuyer sur [Hand On] ou [Auto On] pour revenir au fonctionnement normal.

Les réglages des paramètres par défaut sont restaurés lors du démarrage. Celui-ci peut prendre plus de temps que la normale.

5. L'alarme 80, Init. variateur s'affiche.

6. Appuyer sur [Reset] pour revenir au mode d'exploitation.

#### Procédure d'initialisation manuelle

1. Mettre l'unité hors tension et attendre que l'affichage s'éteigne.

2. Appuyer simultanément sur [Status], [Main Menu] et [OK] sur le GLCP ou sur [Menu] et [OK] sur le NLCP lors de la mise sous tension de l'unité (environ 5 s ou jusqu'à ce qu'un clic retentisse et que le ventilateur démarre).

<span id="page-25"></span>

Les réglages des paramètres par défaut sont restaurés pendant le démarrage. Celui-ci peut prendre plus de temps que la normale.

- 1a [1] PM, SPM non saillant

- 1b [2] PM, IPM saillant, non Sat.

- 1c [3] PM, IPM saillant, Sat

L'initialisation manuelle ne réinitialise pas les informations suivantes :

- Paramétre 15-00 Operating hours

- Paramétre 15-03 Power Up's

- Paramétre 15-04 Over Temp's

2. Sélectionner [0] Boucle ouverte au paramétre 1-00 Configuration Mode.

**AVIS!**

**Le retour codeur n'est pas pris en charge pour les moteurs PM.**

- Paramétre 15-05 Over Volt's

## 3.2 Programmation de base

### 3.2.1 Configuration de moteur asynchrone

Saisir les données du moteur suivantes dans l'ordre indiqué. Ces informations sont disponibles sur la plaque signalétique du moteur.

1. Paramétre 1-20 Motor Power.

2. Paramétre 1-22 Motor Voltage.

3. Paramétre 1-23 Motor Frequency.

4. Paramétre 1-24 Motor Current.

5. Paramétre 1-25 Motor Nominal Speed.

Pour une performance optimale en mode VVC<sup>+</sup> , des données de moteur supplémentaires sont nécessaires pour le réglage des paramètres suivants.

6. Paramétre 1-30 Stator Resistance (Rs).

7. Paramétre 1-31 Rotor Resistance (Rr).

8. Paramétre 1-33 Stator Leakage Reactance (X1).

9. Paramétre 1-35 Main Reactance (Xh).

Les données sont disponibles sur la fiche technique du moteur (ces données ne sont généralement pas disponibles sur la plaque signalétique du moteur). Lancer une AMA complète à l'aide du paramétre 1-29 Automatic Motor Adaption (AMA) [1] AMA activée compl. ou saisir les paramètres manuellement.

#### Ajustement en fonction des applications en mode VVC<sup>+</sup>

VVC<sup>+</sup> est le mode de commande le plus robuste. Dans la plupart des situations, il assure un fonctionnement optimal sans nécessiter aucun autre réglage. Lancer une AMA complète pour assurer une performance optimale.

### 3.2.2 Configuration de moteur PM en VVC<sup>+</sup>

#### Étapes de programmation initiale

1. Régler le paramétre 1-10 Motor Construction sur les options suivantes pour activer l'exploitation de moteur PM :

#### Programmation des données du moteur

Une fois l'une des options de moteur PM sélectionnée au paramétre 1-10 Motor Construction, les paramètres liés au moteur PM dans les groupes de paramètres 1-2* Données moteur, 1-3* Données av. moteur et 1-4* Données av. moteur II sont actifs.

Les informations sont disponibles sur la plaque signalétique du moteur et sur la fiche technique du moteur.

Programmer les paramètres suivants dans l'ordre donné :

1. Paramétre 1-24 Motor Current.

2. Paramétre 1-26 Motor Cont. Rated Torque.

3. Paramétre 1-25 Motor Nominal Speed.

4. Paramétre 1-39 Motor Poles.

5. Paramétre 1-30 Stator Resistance (Rs). Saisir la résistance des enroulements du stator de la phase au commun (Rs). Si seules les données phase à phase sont disponibles, diviser la valeur phase à phase par 2 pour obtenir la valeur de la phase au commun (point étoile).

   - Il est aussi possible de mesurer la valeur avec un ohmmètre, qui tient également compte de la résistance du câble. Diviser la valeur mesurée par 2 et saisir le résultat.

6. Paramétre 1-37 d-axis Inductance (Ld). Saisir l'inductance de l'axe direct du moteur PM de la phase au commun.

Si seules les données phase à phase sont disponibles, diviser la valeur phase à phase par 2 pour obtenir la valeur de la phase au commun (point étoile). Il est aussi possible de mesurer la valeur avec un inductancemètre, qui tient également compte de l'inductance du câble. Diviser la valeur mesurée par 2 et saisir le résultat.

7. Paramétre 1-40 Back EMF at 1000 RPM. Saisir la force contre-électromotrice du moteur PM phase à phase à la vitesse mécanique de 1000 tr/min (valeur efficace). La force contreélectromotrice est la tension générée par un moteur PM lorsqu'aucun variateur de fréquence n'est connecté et que l'arbre est tourné vers l'extérieur. Généralement, la force contre-électro-

<span id="page-26"></span>

motrice est spécifiée comme mesure entre deux phases pour la vitesse nominale du moteur ou pour 1000 tr/min. Si la valeur n'est pas disponible pour une vitesse de moteur de 1000 tr/min, calculer la valeur correcte comme suit. Par exemple, si la force contre-électromotrice à 1800 tr/min est de 320 V, la FCEM à 1000 tr/min se calcule comme suit :

FCEM = (tension / tr/min) * 1000 = (320/1800) * 1000 = 178.

- Programmer cette valeur au paramétre 1-40 Back EMF at 1000 RPM.

## Test de fonctionnement du moteur

1. Démarrer le moteur à vitesse faible (100 à 200 tr/ min). Si le moteur ne tourne pas, vérifier l'installation, la programmation générale et les données de moteur.

## Parking

Cette fonction est recommandée pour les applications où le moteur tourne à faible vitesse (p. ex. le moulinet dans les applications de ventilateur). Le Paramétre 2-06 Parking Current et le paramétre 2-07 Parking Time peuvent être ajustés. Augmenter le réglage d'usine de ces paramètres pour les applications à forte inertie.

Démarrer le moteur à vitesse nominale. Si l'application ne fonctionne pas bien, vérifier les réglages PM VVC<sup>+</sup> . Le Tableau 3.13 donne des recommandations en fonction des applications.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Application</strong></th><th><strong>Réglages</strong></th></tr>
<tr><td>Applications à faible inertie<br>Icharge/Imoteur &lt; 5</td><td><strong>•</strong> <sup>Multiplier la valeur du</sup><br>paramétre 1-17 Voltage ﬁlter time const. par un facteur compris entre 5 et 10.<br><strong>•</strong> <sup>Réduire la valeur du</sup><br>paramétre 1-14 Damping Gain.<br><strong>•</strong> <sup>Réduire la valeur (&lt; 100 %) du</sup> paramétre 1-66 Min. Current at Low Speed.</td></tr>
<tr><td>Applications à inertie moyenne<br>50 &gt; Icharge/Imoteur &gt; 5</td><td>Conserver les valeurs calculées.</td></tr>
<tr><td>Applications à forte inertie Icharge/Imoteur &gt; 50</td><td>Augmenter les valeurs des paramétre 1-14 Damping Gain, paramétre 1-15 Low Speed Filter Time Const. et paramétre 1-16 High Speed Filter Time Const..</td></tr>
</table>
</div>

![](_img/p0026-12.png){width=313px}

**Tableau 3.13 Recommandations en fonction des applications**

Si le moteur commence à osciller à une certaine vitesse, augmenter le paramétre 1-14 Damping Gain. Augmenter la valeur par petits incréments.

Le couple de démarrage peut être réglé au paramétre 1-66 Min. Current at Low Speed. 100 % fournit un couple de démarrage égal au couple nominal.

### 3.2.3 Adaptation auto. au moteur (AMA)

Pour optimiser la compatibilité entre le variateur de fréquence et le moteur en mode VVC<sup>+</sup> , lancer l'AMA.

- Le variateur de fréquence construit un modèle mathématique du moteur pour la régulation du courant de sortie du moteur, ce qui améliore sa performance.

- Il est parfois impossible d'effectuer une version complète du test sur certains moteurs. Dans ce cas, sélectionner [2] AMA activée réduite au paramétre 1-29 Automatic Motor Adaption (AMA).

- Si des avertissements ou des alarmes se produisent, consulter le chapitre 6.1 Avertissements et alarmes.

- Pour de meilleur résultats, exécuter cette procédure sur un moteur froid.

## Pour lancer une AMA à l'aide du LCP

1. Selon le réglage du paramètre par défaut, connecter les bornes 13 et 27 avant de lancer une AMA.

2. Entrer dans le menu principal.

3. Naviguer jusqu'au groupe de paramètres 1-** Charge et moteur.

4. Appuyer sur [OK].

5. Régler les paramètres du moteur à l'aide des données de la plaque signalétique pour le groupe de paramètres 1-2* Données moteur.

6. Définir la longueur du cable moteur dans le paramétre 1-42 Motor Cable Length.

7. Aller au paramétre 1-29 Automatic Motor Adaption (AMA).

<span id="page-27"></span>

8. Appuyer sur [OK].

9. Sélectionner [1] AMA activée compl.

10. Appuyer sur [OK].

11. Le test s'effectue automatiquement, puis un message indique la fin du test.

En fonction de la puissance, l'AMA peut prendre 3 à 10 minutes.

**AVIS!**

**La fonction AMA ne démarre pas le moteur et ne l'endommage pas.**

<span id="page-28"></span>
