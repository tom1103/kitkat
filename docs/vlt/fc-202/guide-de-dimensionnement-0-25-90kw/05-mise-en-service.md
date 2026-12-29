# 5 Mise en service

**5 5**

## 5.1 Consignes de sécurité

Voir le chapitre 2 Sécurité pour connaître les consignes de sécurité générales.

**AVERTISSEMENT**

#### HAUTE TENSION

**Les variateurs de fréquence contiennent des tensions élevées lorsqu'ils sont reliés à l'alimentation secteur CA. Le non-respect de cette instruction peut entraîner la mort ou des blessures graves.**

- **L'installation, le démarrage et la maintenance doivent être effectués uniquement par du personnel qualifié.**

avant de continuer. Répéter la procédure après avoir corrigé la tension.

2. S'assurer que le câblage des équipements optionnels est adapté à l'application.

3. Veiller à ce que tous les dispositifs de l'opérateur soient réglés sur la position OFF. Les portes du panneau doivent être fermées et les couvercles correctement fixés.

4. Mettre l'unité sous tension. Ne pas démarrer le variateur de fréquence pour le moment. Pour les unités avec un sectionneur, utiliser la position ON pour appliquer une tension au variateur de fréquence.

## 5.3 Exploitation du panneau de commande local

Avant de mettre sous tension :

1. Fermer correctement le cache.

2. Vérifier que tous les presse-étoupes sont bien serrés.

3. S'assurer que l'alimentation d'entrée de l'unité est désactivée et verrouillée. Ne pas compter sur les sectionneurs du variateur de fréquence pour l'isolation de l'alimentation d'entrée.

4. Vérifier l'absence de tension aux bornes d'entrée L1 (91), L2 (92) et L3 (93), phase-phase et phaseterre.

5. Vérifier l'absence de tension aux bornes de sortie 96 (U), 97 (V) et 98 (W), phase-phase et phaseterre.

6. Contrôler la continuité du moteur en mesurant les valeurs en Ω aux bornes U-V (96-97), V-W (97-98) et W-U (98-96).

7. Vérifier la bonne mise à la terre du variateur de fréquence et du moteur.

8. Inspecter le variateur de fréquence pour détecter les connexions desserrées sur les bornes.

9. Contrôler que la tension d’alimentation correspond bien à la tension du variateur de fréquence et du moteur.

## 5.2 Application d'alimentation

Le panneau de commande local (LCP) correspond à l'ensemble composé d'un écran et d'un clavier à l'avant de l'unité.

**Le LCP comporte plusieurs fonctions utilisateur :**

- Démarrage, arrêt et vitesse de contrôle en commande locale.

- Affichage des données d'exploitation, de l'état, des avertissements et mises en garde.

- Programmer les fonctions du variateur de fréquence.

- Reset manuel du variateur de fréquence après une panne lorsque le reset automatique est inactif.

Un LCP numérique (NLCP) est aussi disponible en option. Le NLCP fonctionne de la même manière que le LCP. Consulter le Guide de programmation correspondant pour savoir comment utiliser le NLCP.

**AVIS!**

**Pour une mise en service par PC, installer le Logiciel de programmation MCT 10. Le logiciel peut être téléchargé (version de base) ou commandé (version avancée, numéro de code 130B1000). Pour plus d'informations et pour en savoir plus sur les téléchargements, voir [www.danfoss.com/BusinessAreas/DrivesSolutions/Software](http://www.danfoss.com/BusinessAreas/DrivesSolutions/Software+MCT10/MCT10+Downloads.htm) **[+MCT10/MCT10+Downloads.htm.](http://www.danfoss.com/BusinessAreas/DrivesSolutions/Software+MCT10/MCT10+Downloads.htm)**

Appliquer une tension au variateur de fréquence en procédant comme suit :

1. S'assurer que la tension d'entrée est équilibrée avec une marge de 3 %. Si ce n'est pas le cas, corriger le déséquilibre de la tension d'entrée

<span id="page-31"></span>

### 5.3.1 Disposition du panneau de commande local graphique

Le panneau de commande local graphique (GLCP) est divisé en quatre groupes fonctionnels (voir l'Illustration 5.1).

##### A. Zone d'affichage

- B. Touches de menu de l'affichage.

- C. Touches de navigation et voyants.

- D. Touches d'exploitation et reset

![](_img/p0031-09.png){width=308px}

**Illustration 5.1 GLCP**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Aﬃchage</strong></th><th><strong>Paramètre</strong></th><th><strong>Réglage par défaut</strong></th></tr>
<tr><td>1</td><td>Paramétre 0-20 Display Line 1.1 Small</td><td>[1617] Vitesse moteur [tr/min]</td></tr>
<tr><td>2</td><td>Paramétre 0-21 Display Line 1.2 Small</td><td>[1614] Courant moteur</td></tr>
<tr><td>3</td><td>Paramétre 0-22 Display Line 1.3 Small</td><td>[1610] Puissance moteur [kW]</td></tr>
<tr><td>4</td><td>Paramétre 0-23 Display Line 2 Large</td><td>[1613] Fréquence moteur</td></tr>
<tr><td>5</td><td>Paramétre 0-24 Display Line 3 Large</td><td>[1602] Réf. %</td></tr>
</table>
</div>

**Tableau 5.1 Légende de l'Illustration 5.1, Zone d'affichage**

##### B. Touches de menu de l'affichage

Les touches de menu permettent d'accéder aux menus, de configurer des paramètres, de naviguer parmi les modes d'affichage d'état en fonctionnement normal et de visualiser des données de la mémoire des défauts.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th><strong>Touche</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>6</td><td>Status</td><td>Indique les informations d'exploitation.</td></tr>
<tr><td>7</td><td>Quick Menu</td><td>Permet d'accéder aux paramètres de programmation pour des instructions de conﬁguration initiale et de nombreuses instructions détaillées pour l'application.</td></tr>
<tr><td>8</td><td>Main Menu</td><td>Permet d'accéder à tous les paramètres de programmation.</td></tr>
<tr><td>9</td><td>Alarm Log</td><td>Aﬃche une liste des avertissements actuels, les 10 dernières alarmes et le journal de maintenance.</td></tr>
</table>
</div>

**Tableau 5.2 Légende de l'Illustration 5.1, Touches de menu de l'affichage**

##### C. Touches de navigation et voyants (LED)

Les touches de navigation servent à programmer des fonctions et à déplacer le curseur à l'écran. Elles peuvent aussi permettre de commander la vitesse en mode local. Trois voyants d'état du variateur de fréquence se trouvent également dans cette zone.

##### A. Zone d'affichage

La zone d'affichage est activée lorsque le variateur de fréquence est alimenté par la tension secteur, par une borne du circuit CC ou par une alimentation 24 V CC externe.

L'information affichée sur le LCP peut être personnalisée pour les applications de l'utilisateur. Sélectionner les options dans le Menu rapide Q3-13 Régl. affichage.

||**Touche**|**Fonction**|
|---|---|---|
|10|Back|Renvoie à l'étape ou à la liste du niveau<br>précédent de la structure de menu.|
|11|Cancel|Annule la dernière modification ou<br>commande tant que le mode d'affichage<br>n'est pas modifié.|
|12|Info|Utiliser pour lire une définition de la fonction<br>affichée.|
|13|Touches de<br>navigation|Utiliser les touches de navigation pour se<br>déplacer entre les options du menu.|
|14|OK|Appuyer sur OK pour accéder aux groupes<br>de paramètres ou pour activer un choix.|

**Tableau 5.3 Légende de l'Illustration 5.1, Touches de navigation**

<span id="page-32"></span>

##### Mise en service

![](_img/p0032-03.png){width=313px}

**Tableau 5.4 Légende de l'Illustration 5.1, Voyants (LED)**

##### D. Touches d'exploitation et reset

Les touches d'exploitation se trouvent en bas du LCP.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th><strong>Touche</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>18</td><td>Hand On</td><td>Démarre le variateur de fréquence en commande locale.<br><strong>•</strong> <sup>Un signal d'arrêt externe via une entrée</sup> de commande ou la communication série annule la commande locale (Hand on).</td></tr>
<tr><td>19</td><td>Oﬀ</td><td>Arrête le moteur mais ne coupe pas la tension appliquée au variateur de fréquence.</td></tr>
<tr><td>20</td><td>Auto On</td><td>Met le système en mode d'exploitation à distance.<br><strong>•</strong> <sup>Répond à un ordre de démarrage externe</sup> via des bornes de commande ou la communication série.</td></tr>
<tr><td>21</td><td>Reset</td><td>Réinitialise le variateur de fréquence manuel-lement après qu'une panne a été corrigée.</td></tr>
</table>
</div>

**Tableau 5.5 Légende de l'Illustration 5.1, Touches d'exploitation et reset**

**AVIS!**

**Le contraste de l'affichage peut être réglé en appuyant sur [Status] et [** ▲ **]/[** ▼ **].**

### 5.3.2 Réglage des paramètres

La réalisation d'une programmation correcte des applications nécessite souvent de régler des fonctions dans plusieurs paramètres connexes. Les détails des paramètres sont indiqués au chapitre 9.2 Structure du menu des paramètres.

Les données de programmation sont enregistrées en interne sur le variateur de fréquence.

- Pour la sauvegarde, charger les données dans la mémoire du LCP.

- Pour télécharger des données vers un autre variateur de fréquence, connecter le LCP à cette unité et télécharger les réglages enregistrés.

- La restauration des réglages d'usine par défaut ne modifie pas les données stockées dans la mémoire du LCP.

### 5.3.3 Chargement/téléchargement des données depuis/vers le LCP

1. Appuyer sur [Off] pour arrêter le moteur avant de charger ou télécharger des données.

2. Appuyer sur [Main Menu], sélectionner le paramétre 0-50 LCP Copy et appuyer sur [OK].

3. Sélectionner [1] Ecrit.PAR. LCP pour charger les données vers le LCP ou [2] Lect.PAR.LCP pour télécharger les données depuis le LCP.

4. Appuyer sur [OK]. Une barre de progression indique l'avancement du chargement ou du téléchargement.

5. Appuyer sur [Hand On] ou [Auto On] pour revenir au fonctionnement normal.

### 5.3.4 Modification des réglages des paramètres

Accéder aux réglages des paramètres et les modifier à partir de Quick Menu ou de Main Menu. Quick Menu permet uniquement d'accéder à un nombre limité de paramètres.

1. Appuyer sur [Quick Menu] ou [Main Menu] sur le LCP.

2. Appuyer sur [▲] [▼] pour se déplacer dans les groupes de paramètres et sur [OK] pour sélectionner un groupe de paramètres.

3. Appuyer sur [▲] [▼] pour se déplacer entre les paramètres et sur [OK] pour sélectionner un paramètre.

4. Appuyer sur [▲] [▼] pour modifier la valeur de réglage d'un paramètre.

5. Appuyer sur [◄] [►] pour changer de chiffre quand un paramètre décimal est en cours de modification.

6. Appuyer sur [OK] pour accepter la modification.

7. Appuyer deux fois sur [Back] pour entrer dans Status, ou appuyer sur [Main Menu] une fois pour accéder au menu principal.

<span id="page-33"></span>

##### Afficher les modifications

Quick Menu Q5 - Changes Made répertorie tous les paramètres modifiés par rapport aux réglages d'usine.

- La liste indique uniquement les paramètres qui sont en cours de modification.

- Les paramètres restaurés aux valeurs par défaut ne sont pas répertoriés.

- Le message Vide indique qu'aucun paramètre n'a été modifié.

### 5.3.5 Restauration des réglages par défaut

**AVIS!**

**Risque de perte de la programmation, des données moteur, de la localisation et des dossiers de surveillance lors de la restauration des réglages par défaut. Pour réaliser une sauvegarde, charger les données vers le LCP avant l'initialisation.**

Les réglages des paramètres par défaut sont restaurés lors du démarrage. Celui-ci peut prendre plus de temps que la normale.

6. L'alarme 80, Init. variateur s'affiche.

7. Appuyer sur [Reset] pour revenir au mode d'exploitation.

##### Procédure d'initialisation manuelle

1. Mettre l'unité hors tension et attendre que l'affichage s'éteigne.

2. Appuyer simultanément sur [Status], [Main Menu] et [OK] lors de la mise sous tension de l'unité (environ 5 s ou jusqu'à ce qu'un clic retentisse et que le ventilateur démarre).

Les réglages des paramètres par défaut sont restaurés pendant le démarrage. Celui-ci peut prendre plus de temps que la normale.

L'initialisation manuelle ne réinitialise pas les informations suivantes :

Pour restaurer les paramètres par défaut, initialiser le variateur de fréquence. L'initialisation peut se faire via le paramétre 14-22 Operation Mode (recommandé) ou manuellement.

   - Paramétre 15-00 Operating hours.

   - Paramétre 15-03 Power Up's.

   - Paramétre 15-04 Over Temp's.

- L'initialisation à l'aide du paramétre 14-22 Operation Mode ne réinitialise pas les réglages du variateur de fréquence tels que les heures de fonctionnement, les sélections de communication série, les réglages du menu personnel, le journal des pannes, le journal des alarmes et les autres fonctions de surveillance.

- L'initialisation manuelle efface toutes les données du moteur, de programmation, de localisation et de surveillance et restaure les réglages d'usine par défaut.

**Procédure d'initialisation recommandée, via le paramétre 14-22 Operation Mode**

1. Appuyer deux fois sur [Main Menu] pour accéder aux paramètres.

2. Naviguer jusqu'au paramétre 14-22 Operation Mode et appuyer sur [OK].

3. Aller jusqu'à [2] Initialisation puis appuyer sur [OK].

4. Mettre l'unité hors tension et attendre que l'affichage s'éteigne.

5. Mettre l'unité sous tension.

   - Paramétre 15-05 Over Volt's.

- 5.4 Programmation de base

### 5.4.1 Mise en service avec SmartStart

L'assistant SmartStart permet la configuration rapide du

moteur de base et l'application des paramètres.

- À la première mise sous tension ou après l'initialisation du variateur de fréquence, SmartStart démarre automatiquement.

- Suivre les instructions à l'écran pour terminer la mise en service du variateur de fréquence. Toujours réactiver SmartStart en sélectionnant Quick Menu Q4 - SmartStart.

- Pour une mise en service sans l'assistant SmartStart, se reporter au chapitre 5.4.2 Mise en service via [Main Menu] ou au Guide de programmation.

**AVIS!**

**Les données du moteur sont nécessaires à la configuration SmartStart. Les données requises sont normalement disponibles sur la plaque signalétique du moteur.**

Le SmartStart configure le variateur de fréquence en 3 phases, chacune étant composée de plusieurs étapes (voir le Tableau 5.6).

<span id="page-34"></span>

##### Mise en service

![](_img/p0034-03.png){width=313px}

4. Utiliser les touches de navigation pour accéder au paramétre 0-03 Regional Settings et appuyer sur [OK].

![](_img/p0034-05.png){width=212px}

**Illustration 5.4 Réglages de base**

**Tableau 5.6 SmartStart, Configuration en 3 phases**

### 5.4.2 Mise en service via [Main Menu]

Les réglages des paramètres recommandés sont prévus à des fins de démarrage et de vérification. Les réglages de l'application peuvent varier.

Saisir les données lorsqu'une tension est appliquée mais avant de faire fonctionner le variateur de fréquence.

1. Appuyer sur [Main Menu] sur le LCP.

2. Utiliser les touches de navigation pour accéder au groupe de paramètres 0-** Fonction./Affichage et appuyer sur [OK].

![](_img/p0034-13.png){width=299px}

*Illustration 5.2 Main Menu*

   5. Utiliser les touches de navigation pour sélectionner [0] International ou [1] Amérique Nord et appuyer sur [OK]. (Cela modifie les réglages par défaut de plusieurs paramètres de base).

   6. Appuyer sur [Main Menu] sur le LCP.

   7. Utiliser les touches de navigation pour accéder au paramétre 0-01 Language.

   8. Sélectionner la langue puis appuyer sur [OK].

   9. Si un cavalier est placé entre les bornes de commande 12 et 27, laisser le

      - paramétre 5-12 Terminal 27 Digital Input sur sa valeur par défaut. Sinon, sélectionner [0] Inactif au paramétre 5-12 Terminal 27 Digital Input.

   10. Effectuer les réglages spécifiques à l'application dans les paramètres suivants :

      - 10a Paramétre 3-02 Minimum Reference.

      - 10b Paramétre 3-03 Maximum Reference.

      - 10c Paramétre 3-41 Ramp 1 Ramp Up Time.

      - 10d Paramétre 3-42 Ramp 1 Ramp Down Time.

      - 10e Paramétre 3-13 Reference Site. Mode hand/auto, Local, À distance.

3. Utiliser les touches de navigation pour accéder au groupe de paramètres 0-0* Réglages de base et appuyer sur [OK].

![](_img/p0034-27.png){width=295px}

*Illustration 5.3 Fonction./Affichage*

### 5.4.3 Configuration de moteur asynchrone

Saisir les données du moteur suivantes. Ces informations sont disponibles sur la plaque signalétique du moteur.

1. Paramétre 1-20 Motor Power [kW] ou paramétre 1-21 Motor Power [HP].

2. Paramétre 1-22 Motor Voltage.

3. Paramétre 1-23 Motor Frequency.

4. Paramétre 1-24 Motor Current.

5. Paramétre 1-25 Motor Nominal Speed.

Pour une performance optimale en mode VVC<sup>+</sup> , des données de moteur supplémentaires sont nécessaires pour

<span id="page-35"></span>

le réglage des paramètres suivants. Les données sont disponibles sur la fiche technique du moteur (ces données ne sont généralement pas disponibles sur la plaque signalétique du moteur). Lancer une adaptation automatique au moteur (AMA) complète à l'aide du paramétre 1-29 Automatic Motor Adaptation (AMA) [1] AMA activée compl. ou saisir les paramètres manuellement. Le Paramétre 1-36 Iron Loss Resistance (Rfe) est toujours saisi manuellement.

6. Paramétre 1-30 Stator Resistance (Rs).

7. Paramétre 1-31 Rotor Resistance (Rr).

8. Paramétre 1-33 Stator Leakage Reactance (X1).

9. Paramétre 1-34 Rotor Leakage Reactance (X2).

10. Paramétre 1-35 Main Reactance (Xh).

11. Paramétre 1-36 Iron Loss Resistance (Rfe).

##### Ajustement en fonction des applications en mode VVC<sup>+</sup>

VVC<sup>+</sup> est le mode de commande le plus robuste. Dans la plupart des situations, il assure un fonctionnement optimal sans nécessiter aucun autre réglage. Lancer une AMA complète pour assurer une performance optimale.

### 5.4.4 Configuration de moteur PM en VVC<sup>+</sup>

**AVIS!**

**Utiliser uniquement un moteur à aimant permanent (PM) avec ventilateurs et pompes.**

##### Étapes de programmation initiale

1. Activer l'exploitation de moteur PM au Paramétre 1-10 Motor Construction, sélectionner [1] PM, SPM non saillant.

2. Régler le paramétre 0-02 Motor Speed Unit sur [0] Tr/min

##### Programmation des données du moteur

Après avoir sélectionné Moteur PM au paramétre 1-10 Motor Construction, les paramètres liés au moteur PM dans les groupes de paramètres 1-2* Données moteur, 1-3* Données av. moteur et 1-4* sont actifs. Les données nécessaires sont disponibles sur la plaque signalétique du moteur et sur la fiche technique du moteur.

Programmer les paramètres suivants dans l'ordre donné :

1. Paramétre 1-24 Motor Current.

2. Paramétre 1-26 Motor Cont. Rated Torque.

3. Paramétre 1-25 Motor Nominal Speed.

4. Paramétre 1-39 Motor Poles.

5. Paramétre 1-30 Stator Resistance (Rs).

Saisir la résistance des enroulements du stator de la phase au commun (Rs). Si seules les données phase à phase sont disponibles, diviser la valeur phase à phase par 2 pour obtenir la valeur de la phase au commun (point étoile).

6. Paramétre 1-37 d-axis Inductance (Ld). Saisir l'inductance de l'axe direct du moteur PM de la phase au commun. Si seules les données phase à phase sont disponibles, diviser la valeur phase à phase par 2 pour obtenir la valeur de la phase au commun (point étoile).

7. Paramétre 1-40 Back EMF at 1000 RPM. Saisir la force contre-électromotrice du moteur PM phase à phase à la vitesse mécanique de 1000 tr/min (valeur efficace). La force contreélectromotrice est la tension générée par un moteur PM lorsqu'aucun variateur de fréquence n'est connecté et que l'arbre est tourné vers l'extérieur. Généralement, la force contre-électromotrice est spécifiée comme mesure entre deux phases pour la vitesse nominale du moteur ou pour 1000 tr/min. Si la valeur n'est pas disponible pour une vitesse de moteur de 1000 tr/min, calculer la valeur correcte comme suit. Si la force contre-électromotrice est p. ex. de 320 V à 1800 tr/min, sa valeur à 1000 tr/min peut être calculée comme suit : FCEM = (tension / tr/min) * 1 000 = (320/1 800) * 1 000 = 178. Ceci est donc la valeur qui doit être programmée pour le paramétre 1-40 Back EMF at 1000 RPM.

##### Test de fonctionnement du moteur

1. Démarrer le moteur à vitesse faible (100 à 200 tr/ min). Si le moteur ne tourne pas, vérifier l'installation, la programmation générale et les données de moteur.

2. Vérifier si la fonction au démarrage au paramétre 1-70 PM Start Mode est adaptée aux exigences de l'application.

##### Détection position rotor

Cette fonction est recommandée pour les applications où le moteur démarre depuis la position de veille, p. ex. les pompes ou les convoyeurs. Sur certains moteurs, un signal sonore est émis lors de l'envoi de l'impulsion. Cela n'endommage pas le moteur.

##### Parking

Cette fonction est recommandée pour les applications où le moteur tourne à faible vitesse, p. ex. le moulinet dans les applications de ventilateur. Le Paramétre 2-06 Parking Current et le paramétre 2-07 Parking Time peuvent être ajustés. Augmenter le réglage d'usine de ces paramètres pour les applications à forte inertie.

Démarrer le moteur à vitesse nominale. Si l'application ne fonctionne pas bien, vérifier les réglages PM VVC<sup>+</sup> . Les

<span id="page-36"></span>

réglages recommandés en fonction des applications sont indiqués dans le Tableau 5.7.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Application</strong></th><th><strong>Réglages</strong></th></tr>
<tr><td>Applications à faible inertie<br>Icharge/Imoteur &lt; 5</td><td>Le Paramétre 1-17 Voltage ﬁlter time const. doit être multiplié par un facteur de 5 à 10.<br>Le Paramétre 1-14 Damping Gain doit être diminué.<br>Le Paramétre 1-66 Min. Current at Low Speed doit être diminué (&lt;<br>100 %).</td></tr>
<tr><td>Applications à faible inertie<br>50 &gt; Icharge/Imoteur &gt; 5</td><td>Conserver les valeurs calculées.</td></tr>
<tr><td>Applications à forte inertie Icharge/Imoteur &gt; 50</td><td>Le Paramétre 1-14 Damping Gain, le paramétre 1-15 Low Speed Filter Time Const. et le paramétre 1-16 High Speed Filter Time Const. doivent être augmentés.</td></tr>
<tr><td>Charge élevée à basse vitesse<br>&lt; 30 % (vitesse nominale)</td><td>Le Paramétre 1-17 Voltage ﬁlter time const. doit être augmenté.<br>Le Paramétre 1-66 Min. Current at Low Speed doit être augmenté (s'il est &gt; 100 % trop longtemps, cela peut provoquer une surchauﬀe du moteur).</td></tr>
</table>
</div>

**Tableau 5.7 Réglages recommandés en fonction des applications**

Si le moteur commence à osciller à une certaine vitesse, augmenter le paramétre 1-14 Damping Gain. Augmenter la valeur par petits incréments. En fonction du moteur, une valeur adaptée de ce paramètre peut être 10 % ou 100 % supérieure à la valeur par défaut.

Le couple de démarrage peut être réglé au paramétre 1-66 Min. Current at Low Speed. 100 % fournit un couple de démarrage égal au couple nominal.

### 5.4.5 Configuration du moteur SynRM avec VVC<sup>+</sup>

Cette section décrit la configuration d'un moteur SynRM avec VVC<sup>+</sup> .

##### Programmation des données du moteur

Une fois les étapes de programmation initiale réalisées, les paramètres liés au moteur SynRM dans les groupes de paramètres 1-2* Données moteur, 1-3* Données av. moteur et 1-4* Données av. moteur II sont actifs.

Utiliser les données de la plaque signalétique et de la fiche technique du moteur pour programmer les paramètres suivants dans l'ordre indiqué :

1. Paramétre 1-23 Motor Frequency.

2. Paramétre 1-24 Motor Current.

3. Paramétre 1-25 Motor Nominal Speed.

4. Paramétre 1-26 Motor Cont. Rated Torque.

Lancer une AMA complète à l'aide du

paramétre 1-29 Automatic Motor Adaptation (AMA) [1] AMA activée compl. ou saisir les paramètres suivants manuellement :

1. Paramétre 1-30 Stator Resistance (Rs).

2. Paramétre 1-37 d-axis Inductance (Ld).

3. Paramétre 1-44 d-axis Inductance Sat. (LdSat).

4. Paramétre 1-45 q-axis Inductance Sat. (LqSat).

5. Paramétre 1-48 Inductance Sat. Point.

##### Ajustements en fonction des applications

Démarrer le moteur à vitesse nominale. Si l'application ne fonctionne pas bien, vérifier les réglages SynRM VVC<sup>+</sup> . Le Tableau 5.8 fournit des recommandations en fonction des applications :

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Application</strong></th><th><strong>Réglages</strong></th></tr>
<tr><td>Applications à faible inertie<br>Icharge/Imoteur &lt; 5</td><td>Multiplier le paramétre 1-17 Voltage ﬁlter time const. par un facteur compris entre 5 et 10.<br>Réduire le paramétre 1-14 Damping Gain.<br>Réduire le paramétre 1-66 Min. Current at Low Speed (&lt; 100 %).</td></tr>
<tr><td>Applications à faible inertie<br>50 &gt; Icharge/Imoteur &gt; 5</td><td>Garder les valeurs par défaut.</td></tr>
<tr><td>Applications à forte inertie Icharge/Imoteur &gt; 50</td><td>Augmenter le<br>paramétre 1-14 Damping Gain, le paramétre 1-15 Low Speed Filter Time Const. et le paramétre 1-16 High Speed Filter Time Const..</td></tr>
</table>
</div>

**AVIS!**

**L'assistant SmartStart permet la configuration de base des moteurs SynRM.**

##### Étapes de programmation initiale

Pour activer l'exploitation de moteur SynRM, sélectionner [5] Sync. Reluctance au paramétre 1-10 Motor Construction.

<span id="page-37"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Application</strong></th><th><strong>Réglages</strong></th></tr>
<tr><td>Charge élevée à basse vitesse<br>&lt; 30 % (vitesse nominale)</td><td>Augmenter le paramétre 1-17 Voltage ﬁlter time const..<br>Ajuster le couple de démarrage en augmentant le paramétre 1-66 Min. Current at Low Speed. Un courant de 100 % fournit un couple de démarrage égal au couple nominal. Un fonctionnement à un niveau de courant supérieur à 100 % pendant trop longtemps peut provoquer une surchauﬀe du moteur.</td></tr>
<tr><td>Applications dynamiques</td><td>Augmenter le paramétre 14-41 AEO Minimum Magnetisation dans le cas d'applications ultra-dynamiques. L'ajustement du paramétre 14-41 AEO Minimum Magnetisation garantit un bon équilibre entre le rendement énergétique et la dynamique. Ajuster le paramétre 14-42 Minimum AEO Frequency aﬁn de spéciﬁer la fréquence minimale à laquelle le variateur de fréquence doit utiliser une magnétisation minimale.</td></tr>
<tr><td>Puissances de moteur inférieures à 18 kW (24 HP)</td><td>Éviter les rampes de décélération courtes.</td></tr>
</table>
</div>

**Tableau 5.8 Recommandations pour diverses applications**

Si le moteur commence à osciller à une certaine vitesse, augmenter le paramétre 1-14 Damping Gain. Augmenter la valeur du gain d'amortissement par petits incréments. En fonction du moteur, ce paramètre peut être réglé sur une valeur de 10 à 100 % supérieure à la valeur par défaut.

### 5.4.6 Optimisation automatique de l'énergie (AEO)

**AVIS!**

**L'AEO ne concerne pas les moteurs à magnétisation permanente.**

L'AEO (optimisation automatique de l'énergie) est une procédure qui minimise la tension du moteur, réduit la consommation d'énergie, la chaleur et le bruit.

### 5.4.7 Adaptation automatique au moteur (AMA)

L'AMA optimise la compatibilité entre le variateur de fréquence et le moteur.

- Le variateur de fréquence construit un modèle mathématique du moteur pour la régulation du courant de sortie du moteur. La procédure teste également l'équilibre de la phase d'entrée de l'alimentation électrique. Elle compare les caractéristiques du moteur aux données de la plaque signalétique saisies.

- L'arbre moteur ne tourne pas et le moteur n'est pas endommagé lors de l'exécution de l'AMA

- Il est parfois impossible d'effectuer une version complète du test sur certains moteurs. Dans ce cas, sélectionner [2] AMA activée réduite.

- Lorsqu'un filtre de sortie est raccordé au moteur, sélectionner [2] AMA activée réduite.

- Si des avertissements ou des alarmes se produisent, consulter le chapitre 7.4 Liste des avertissements et alarmes.

- Exécuter cette procédure sur un moteur froid pour de meilleurs résultats.

##### Pour lancer une AMA

1. Appuyer sur [Main Menu] pour accéder aux paramètres.

2. Accéder au groupe de paramètres 1-** Charge et moteur et appuyer sur [OK].

3. Accéder au groupe de paramètres 1-2* Données moteur et appuyer sur [OK].

4. Naviguer jusqu'au paramétre 1-29 Automatic Motor Adaptation (AMA) et appuyer sur [OK].

5. Sélectionner [1] AMA activée compl. et appuyer sur [OK].

6. Suivre les instructions à l'écran.

7. Le test s'effectue automatiquement, puis un message indique la fin du test.

8. Les données avancées du moteur sont saisies dans le groupe de paramètres 1-3* Données av. moteur.

Pour activer l'AEO, régler le paramétre 1-03 Torque Characteristics sur [2] Optim.AUTO énergie CT ou [3] Optim.AUTO énergie VT.

<span id="page-38"></span>

## 5.5 Contrôle de la rotation du moteur

**AVIS!**

**Risque d'endommagement des pompes/compresseurs provoqué par la rotation du moteur dans le mauvais sens. Avant de faire fonctionner le variateur de fréquence, vérifier la rotation du moteur.**

## 5.7 Démarrage du système

La procédure décrite dans cette partie exige que le câblage et la programmation de l'application soient terminés. La procédure suivante est recommandée une fois la configuration de l'application terminée.

1. Appuyer sur [Auto On].

Le moteur fonctionne un court instant à 5 Hz ou à la fréquence minimum réglée au paramétre 4-12 Motor Speed Low Limit [Hz].

1. Appuyer sur [Main Menu].

2. Naviguer jusqu'au paramétre 1-28 Motor Rotation Check et appuyer sur [OK].

   2. Appliquer un ordre de marche externe.

   3. Ajuster la référence de la vitesse dans la plage de vitesse.

   4. Arrêter l'ordre de marche externe.

   5. Vérifier les niveaux sonore et de vibration du moteur afin de garantir que le système fonctionne comme prévu.

3. Accéder à [1] Activé.

Le texte suivant s'affiche : Remarque ! Mot. peut tourner dans mauvais sens.

Si des avertissements ou des alarmes se produisent, consulter le chapitre 7.3 Types d'avertissement et d'alarme ou le chapitre 7.4 Liste des avertissements et alarmes.

4. Appuyer sur [OK].

5. Suivre les instructions à l'écran.

**AVIS!**

**Pour changer le sens de rotation, mettre le variateur de fréquence hors tension et attendre que les circuits se déchargent complètement. Intervertir le branchement de 2 des 3 câbles du moteur du côté moteur ou variateur de fréquence de la connexion.**

## 5.6 Test de commande locale

1. Appuyer sur [Hand On] pour envoyer un ordre de démarrage local au variateur de fréquence.

2. Faire accélérer le variateur de fréquence jusqu'à sa vitesse maximum en appuyant sur [▲]. En déplaçant le curseur à gauche du point décimal, il est possible de modifier plus rapidement l'entrée.

3. Noter tout problème d'accélération.

4. Appuyer sur [Off]. Noter tout problème de décélération.

En cas de problème d'accélération ou de décélération, se reporter au chapitre 7.5 Dépannage. Voir le chapitre 7.4 Liste des avertissements et alarmes pour réinitialiser le variateur de fréquence après un déclenchement.

<span id="page-39"></span>
