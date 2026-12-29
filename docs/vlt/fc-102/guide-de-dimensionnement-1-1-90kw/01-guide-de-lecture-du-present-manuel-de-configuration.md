# 1 Guide de lecture du présent Manuel de configuration

**VLT**<sup>®</sup> **HVAC Drive Gamme FC 102**

Ce manuel concerne l'ensemble des variateurs de fréquence VLT<sup>®</sup> HVAC Drive avec la version de logiciel 3.9.x. Le numéro de version du logiciel actuel est indiqué aupar. 15-43 Version logiciel.

**Tableau 1.1 Version logiciel**

La présente publication contient des informations propriétaires de Danfoss. En acceptant et en utilisant ce manuel, l'utilisateur accepte que les informations contenues dans ledit manuel soient utilisées uniquement pour faire fonctionner l'équipement de Danfoss ou l'équipement provenant d'autres fournisseurs, à condition que cet équipement ait été conçu à des fins de communication avec l'équipement de Danfoss sur une liaison de communication série. Cette publication est protégée par les lois danoises sur les droits d'auteur ainsi que par celles de la plupart des autres pays.

Danfoss ne garantit en aucune manière qu'un logiciel produit selon les instructions fournies dans le présent manuel fonctionne correctement dans n'importe quel environnement physique, matériel ou logiciel.

En aucun cas, Danfoss ne pourra être tenue pour responsable des dommages consécutifs, accidentels, spéciaux, indirects ou directs résultant de l'utilisation ou de l'incapacité à utiliser les informations contenues dans ce manuel, même si la société sait que de tels dommages peuvent survenir. En particulier, Danfoss ne saurait être tenue pour responsable des coûts, y compris mais sans limitation, les coûts résultant d'une perte de bénéfices ou de revenus, de la perte ou de dommages causés à un équipement, d'une perte de logiciels, d'une perte de données et des coûts associés à leur remplacement ou à une réclamation de tiers.

Danfoss se réserve le droit de réviser cette publication à tout moment et d'en modifier le contenu sans notification préalable ni obligation d'informer les utilisateurs précédents ou actuels de ces révisions ou modifications.

- Le Manuel de configuration fournit toutes les informations techniques concernant le variateur de fréquence ainsi que la conception et les applications client.

- Le Guide de programmation fournit des informations sur la programmation et comprend une description complète des paramètres.

- Note applicative, guide de déclassement pour température.

- Le Manuel d'utilisation du logiciel de programmation MCT 10 permet à l'utilisateur de configurer le variateur de fréquence à partir d'un environnement PC Windows<sup>™</sup> .

- Logiciel Danfoss VLT<sup>®</sup> Energy Box à l'adresse [www.danfoss.com/BusinessAreas/DrivesSolutions](http://www.danfoss.com/BusinessAreas/DrivesSolutions) puis choisir Téléchargement logiciels.

- Manuel d'utilisation de VLT<sup>®</sup> HVAC Drive BACnet.

- Manuel d'utilisation de VLT<sup>®</sup> HVAC Drive Metasys.

- Manuel d'utilisation de VLT<sup>®</sup> HVAC Drive FLN.

Même si Danfoss a testé et révisé la documentation disponible dans ce manuel, Danfoss n'apporte aucune garantie ni déclaration, expresse ou implicite, relative à la présente documentation, y compris en ce qui concerne sa qualité, ses performances ou sa conformité vis-à-vis d'un objectif particulier.

<span id="page-9"></span>

La documentation technique Danfoss est disponible sur papier auprès du représentant Danfoss local ou en ligne sur :

[www.danfoss.com/BusinessAreas/DrivesSolutions/Documen-](http://www.danfoss.com/BusinessAreas/DrivesSolutions/Documentations/Technical+Documentation.htm) [tations/Technical+Documentation.htm](http://www.danfoss.com/BusinessAreas/DrivesSolutions/Documentations/Technical+Documentation.htm)

**Tableau 1.2**

Le variateur de fréquence est conforme aux exigences de sauvegarde de la capacité thermique de la norme UL508C. Pour plus d'informations, se reporter au chapitre chapitre 6.4.2 Protection thermique du moteur.

Les symboles suivants sont utilisés dans ce document.

**AVERTISSEMENT**

**Indique une situation potentiellement dangereuse qui peut entraîner des blessures graves ou le décès.**

**ATTENTION**

**Indique une situation potentiellement dangereuse qui peut entraîner des blessures superficielles à modérées. Ce signe peut aussi être utilisé pour mettre en garde contre des pratiques dangereuses.**

**AVIS!**

**Fournit des informations importantes, notamment sur les situations qui peuvent entraîner des dégâts matériels.**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Courant alternatif</td><td>CA</td></tr>
<tr><td>Calibre américain des fils</td><td>AWG</td></tr>
<tr><td>Ampère</td><td>A</td></tr>
<tr><td>Adaptation automatique au moteur</td><td>AMA</td></tr>
<tr><td>Limite de courant</td><td>ILIM</td></tr>
<tr><td>Degré Celsius</td><td>°C</td></tr>
<tr><td>Courant continu</td><td>CC</td></tr>
<tr><td>Dépend du variateur</td><td>D-TYPE</td></tr>
<tr><td>Compatibilité électromagnétique</td><td>CEM</td></tr>
<tr><td>Relais thermique électronique</td><td>ETR</td></tr>
<tr><td>Variateur de fréquence</td><td>FC</td></tr>
<tr><td>Gramme</td><td>g</td></tr>
<tr><td>Hertz</td><td>Hz</td></tr>
<tr><td>Cheval-puissance</td><td>HP</td></tr>
<tr><td>KiloHertz</td><td>kHz</td></tr>
<tr><td>Panneau de commande local</td><td>LCP</td></tr>
<tr><td>Mètre</td><td>m</td></tr>
<tr><td>Inductance en millihenry</td><td>mH</td></tr>
<tr><td>Milliampère</td><td>mA</td></tr>
<tr><td>Milliseconde</td><td>ms</td></tr>
<tr><td>Minute</td><td>min</td></tr>
<tr><td>Outil de contrôle du mouvement</td><td>MCT</td></tr>
<tr><td>Nanofarad</td><td>nF</td></tr>
<tr><td>Newton-mètres</td><td>Nm</td></tr>
<tr><td>Courant nominal du moteur</td><td>IM,N</td></tr>
<tr><td>Fréquence nominale du moteur</td><td>fM,N</td></tr>
<tr><td>Puissance nominale du moteur</td><td>PM,N</td></tr>
<tr><td>Tension nominale du moteur</td><td>UM,N</td></tr>
<tr><td>Moteur à magnétisation permanente</td><td>Moteur PM</td></tr>
<tr><td>Tension extrêmement basse de protection</td><td>PELV</td></tr>
<tr><td>Carte à circuits imprimés</td><td>PCB</td></tr>
<tr><td>Courant de sortie nominal onduleur</td><td>IINV</td></tr>
<tr><td>Tours par minute</td><td>tr/min</td></tr>
<tr><td>Bornes régénératives</td><td>Régén</td></tr>
<tr><td>Seconde</td><td>s</td></tr>
<tr><td>Vitesse du moteur synchrone</td><td>ns</td></tr>
<tr><td>Limite de couple</td><td>TLIM</td></tr>
<tr><td>Volts</td><td>V</td></tr>
<tr><td>Courant de sortie maximal</td><td>IVLT,MAX</td></tr>
<tr><td>Courant nominal de sortie fourni par le variateur de fréquence</td><td>IVLT,N</td></tr>
</table>
</div>

**Tableau 1.3 Abréviations**

<span id="page-10"></span>

### 1.1.1 Définitions

#### TM,N

Couple nominal (moteur).

**Variateur de fréquence :**

#### UM

Tension instantanée du moteur.

#### IVLT,MAX

Courant de sortie maximal

#### IVLT,N

Courant nominal de sortie fourni par le variateur de fréquence.

#### UVLT, MAX

Tension de sortie maximale.

#### Entrée :

|**Ordre de commande**|Groupe|Reset, arrêt en roue libre,|
|---|---|---|
|Démarrer et arrêter le<br>moteur raccordé à l'aide|1|reset et arrêt en roue libre,<br>arrêt rapide, freinage CC,|
|du LCP et des entrées||arrêt et touche Off.|
|digitales.|Groupe|Démarrage, impulsion de|
|Les fonctions sont|2|démarrage, inversion,|
|réparties en deux groupes.||démarrage avec inversion,|
|Les fonctions du groupe 1<br>ont une priorité||jogging et gel sortie|
|supérieure aux fonctions|||
|dugroupe 2.|||

**Tableau 1.4 Groupes de fonctions**

**Moteur :**

#### UM,N

Tension nominale du moteur (données de la plaque signalétique).

#### Couple de décrochage

![](_img/p0010-22.png){width=148px}

**Illustration 1.1 Couple de décrochage**

#### ηVLT

Le rendement du variateur de fréquence est défini comme le rapport entre la puissance dégagée et la puissance absorbée.

#### Ordre de démarrage désactivé

Ordre d'arrêt faisant partie du groupe 1 d'ordres de commande, voir le Tableau 1.4.

#### Ordre d'arrêt

Voir Ordres de commande.

#### fJOG

Fréquence du moteur lorsque la fonction jogging est activée (via des bornes digitales).

#### fM

Fréquence du moteur.

#### fMAX

Fréquence maximale du moteur.

#### fMIN

Fréquence minimale du moteur.

#### fM,N

Fréquence nominale du moteur (données de la plaque signalétique).

#### IM

Courant du moteur.

#### IM,N

Courant nominal du moteur (données de la plaque signalétique).

#### nM,N

Vitesse nominale du moteur (données de la plaque signalétique).

**Références :**

#### Référence analogique

Un signal transmis vers les entrées analogiques 53 ou 54 peut prendre la forme de tension ou de courant.

#### Référence bus

Signal appliqué au port de communication série (port FC).

#### Référence prédéfinie

Référence prédéfinie pouvant être réglée de -100 % à +100 % de la plage de référence. Huit références prédéfinies peuvent être sélectionnées par l'intermédiaire des bornes digitales.

#### Référence d'impulsions

Signal impulsionnel appliqué aux entrées digitales (borne 29 ou 33).

#### RéfMAX

Détermine la relation entre l'entrée de référence à 100 % de la valeur de l'échelle complète (généralement 10 V, 20 mA) et la référence résultante. Valeur de référence maximum définie au par. 3-03 Réf. max.

#### PM,N

Puissance nominale du moteur (données de la plaque signalétique).

<span id="page-11"></span>

#### RéfMIN

Détermine la relation entre l'entrée de référence à la valeur 0 % (généralement 0 V, 0 mA, 4 mA) et la référence résultante. Valeur de référence minimum définie au par. 3-02 Référence minimale

#### Autres :

#### Contrôle vectoriel avancé

#### Entrées analogiques

Les entrées analogiques permettent de contrôler diverses fonctions du variateur de fréquence. Il en existe deux types : Entrée de courant, 0-20 mA et 4-20 mA Entrée de tension, 0-10 V CC.

#### Sorties analogiques

Les sorties analogiques peuvent fournir un signal de 0-20 mA, 4-20 mA ou un signal numérique.

#### Adaptation automatique au moteur, AMA

L'algorithme d'AMA détermine, à l'arrêt, les paramètres électriques du moteur raccordé.

#### Résistance de freinage

La résistance de freinage est un module capable d'absorber la puissance de freinage générée lors du freinage par récupération. Cette puissance de freinage régénératif augmente la tension du circuit intermédiaire et un hacheur de freinage veille à transmettre la puissance à la résistance de freinage.

#### Caractéristiques de couple constant (CC)

Caractéristiques de CC que l'on utilise pour les compresseurs frigorifiques à vis et rotatif.

#### Entrées digitales

Les entrées digitales permettent de contrôler diverses fonctions du variateur de fréquence.

#### Sorties digitales

Le variateur de fréquence est doté de 2 sorties à semiconducteurs qui peuvent fournir un signal 24 V CC (max. 40 mA).

#### DSP

Processeur de signal numérique.

#### Sorties relais

Le variateur de fréquence est doté de deux sorties relais programmables.

#### ETR

Le relais thermique électronique correspond à un calcul de charge thermique basé sur la charge instantanée et le temps. Il permet d'estimer la température du moteur.

#### GLCP

Panneau de commande local graphique (LCP102).

#### Initialisation

#### Cycle d'utilisation intermittent

Une utilisation intermittente fait référence à une séquence de cycles d'utilisation. Chaque cycle consiste en une période en charge et une période à vide. Le fonctionnement peut être périodique ou non périodique.

#### LCP

Le panneau de commande local constitue une interface complète d'utilisation et de programmation du variateur de fréquence. Le LCP est amovible et peut être installé à l'aide d'un kit de montage à une distance maximale de 3 mètres du variateur de fréquence, par exemple dans un panneau frontal.

Le LCP est disponible en deux versions :

- LCP101 numérique (NLCP)

- LCP102 graphique (GLCP)

#### lsb

Bit de poids faible.

#### MCM

Abréviation de Mille Circular Mil, unité de mesure américaine de la section de câble. 1 MCM = 0,5067 mm<sup>2</sup> .

#### msb

Bit de poids fort.

#### NLCP

Panneau de commande local numérique LCP 101

#### Paramètres en ligne/hors ligne

Les modifications apportées aux paramètres en ligne sont activées directement après modification de la valeur de données. Appuyer sur [OK] pour activer les modifications apportées aux paramètres hors ligne.

#### Régulateur PID

Le régulateur PID maintient la vitesse, la pression, la température, etc. souhaitées en adaptant la fréquence de sortie à la variation de charge.

#### RCD

Relais de protection différentielle.

#### Process

Enregistrement des réglages des paramètres dans quatre process. Il est possible de passer d'un process à l'autre et d'en éditer un pendant qu'un autre est actif.

#### SFAVM

Type de modulation appeléStatorFlux orientedAsynchronousVectorModulation (modulation vectorielle asynchrone à flux statorique orienté, 14-00 Type modulation).

#### Compensation du glissement

Le variateur de fréquence compense le glissement du moteur en augmentant la fréquence en fonction de la charge du moteur mesurée, la vitesse du moteur restant ainsi quasiment constante.

Si l'on effectue une initialisation (14-22 Mod. exploitation), les paramètres programmables du variateur de fréquence reviennent à leurs valeurs par défaut.

<span id="page-12"></span>

#### Contrôleur logique avancé (SLC)

Le SLC est une séquence d'actions définies par l'utilisateur exécutées lorsque les événements associés définis par l'utilisateur sont évalués comme étant TRUE (vrai) par le SLC.

#### Thermistance

Résistance dépendant de la température placée à l'endroit où l'on souhaite surveiller la température (variateur de fréquence ou moteur).

#### Alarme

État résultant de situations de panne, p. ex. en cas de surchauffe du variateur de fréquence ou lorsque celui-ci protège le moteur, le processus ou le mécanisme. Le redémarrage est impossible tant que l'origine de la panne n'a pas été résolue ; l'état d'alarme est annulé par un reset ou, dans certains cas, grâce à un reset programmé automatiquement. L'alarme ne peut pas être utilisée à des fins de sécurité des personnes.

#### Alarme verrouillée

État résultant de situations de panne lorsque le variateur de fréquence assure sa propre protection et nécessitant une intervention physique, p. ex. si la sortie du variateur fait l'objet d'un court-circuit. Une alarme verrouillée peut être annulée en coupant l'alimentation secteur, en trouvant l'origine de la panne et en reconnectant le variateur de fréquence. Le redémarrage est impossible tant que l'état d'alarme n'a pas été annulé par un reset ou, dans certains cas, grâce à un reset programmé automatiquement. L'alarme verrouillée ne peut pas être utilisée à des fins de sécurité des personnes.

### 1.1.2 Facteur de puissance

Le facteur de puissance est le rapport entre I1 et IRMS.

![](_img/p0012-13.png){width=120px}

Facteur de puissance pour alimentation triphasée :

![](_img/p0012-15.png){width=125px}

Le facteur de puissance indique dans quelle mesure le variateur de fréquence impose une charge à l'alimentation secteur.

Plus le facteur de puissance est bas, plus l'IRMS est élevé pour la même performance en kW.

![](_img/p0012-18.png){width=106px}

En outre, un facteur de puissance élevé indique que les différents harmoniques de courant sont faibles. Les bobines CC intégrées aux variateurs de fréquence génèrent un facteur de puissance élevé, qui minimise la charge imposée à l'alimentation secteur.

#### Caractéristiques de couple variable (CV)

Caractéristiques de couple variable que l'on utilise pour les pompes et les ventilateurs.

#### VVC<sup>plus</sup>

Si on la compare au contrôle standard de proportion tension/fréquence, la commande vectorielle de tension (VVC<sup>plus</sup> ) améliore la dynamique et la stabilité, à la fois lorsque la référence de vitesse est modifiée et lorsqu'elle est associée au couple de charge.

## 60 ° AVM

Type de modulation appelé 60° Asynchronous Vector Modulation (modulation vectorielle asynchrone 60°) (voir 14-00 Type modulation).
