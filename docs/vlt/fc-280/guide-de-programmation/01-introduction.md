# 1 Introduction

## 1.1 Comment lire ce guide de programmation

### 1.1.1 Objet de ce manuel

Ce guide de programmation fournit des informations sur le contrôle du variateur de fréquence, l'accès aux paramètres, la programmation et le dépannage.

Ce guide de programmation est réservé à du personnel qualifié familier avec le variateur de fréquence VLT<sup>®</sup> Midi Drive FC 280.

Il convient de lire les instructions avant la programmation et de respecter les procédures dans ce manuel. VLT<sup>®</sup> est une marque déposée.

### 1.1.2 Ressources supplémentaires

Les ressources supplémentaires sont :

- Le Manuel d'utilisation du VLT<sup>®</sup> Midi Drive FC 280 fournit les informations nécessaires à l'installation et au fonctionnement du variateur de fréquence.

- Le Manuel de configuration du VLT<sup>®</sup> Midi Drive FC 280 fournit toutes les informations techniques concernant le variateur de fréquence ainsi que sur la conception et les applications client.

Contacter le fournisseur Danfoss local ou aller sur [drives.danfoss.com/knowledge-center/technical-documen-](http://drives.danfoss.com/knowledge-center/technical-documentation/) [tation/ pour télécharger la documentation.](http://drives.danfoss.com/knowledge-center/technical-documentation/)

### 1.1.3 Version de document et de logiciel

Ce manuel est régulièrement révisé et mis à jour. Toutes les suggestions d'amélioration sont les bienvenues. Le Tableau 1.1 indique la version du document et la version logicielle correspondante.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Édition</strong></th><th><strong>Remarques</strong></th><th><strong>Version logiciel</strong></th></tr>
<tr><td>MG07C3</td><td>Dernière mise à jour de la version logicielle</td><td>1.2</td></tr>
</table>
</div>

**Tableau 1.1 Version de document et de logiciel**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>°C</td><td>Degrés Celsius</td></tr>
<tr><td>°F</td><td>Fahrenheit</td></tr>
<tr><td>CA</td><td>Courant alternatif</td></tr>
<tr><td>AEO</td><td>Optimisation automatique de l'énergie</td></tr>
<tr><td>ACP</td><td>Processeur de contrôle de l'application</td></tr>
<tr><td>AWG</td><td>American Wire Gauge (calibre américain des ﬁls)</td></tr>
<tr><td>AMA</td><td>Adaptation automatique au moteur</td></tr>
<tr><td>CC</td><td>Courant continu</td></tr>
<tr><td>EEPROM</td><td>Mémoire morte programmable eﬀaçable électriquement</td></tr>
<tr><td>CEM</td><td>Compatibilité électromagnétique</td></tr>
<tr><td>EMI</td><td>Interférence électromagnétique</td></tr>
<tr><td>DES</td><td>Décharge électrostatique</td></tr>
<tr><td>ETR</td><td>Relais thermique électronique</td></tr>
<tr><td>fM,N</td><td>Fréquence nominale du moteur</td></tr>
<tr><td>FC</td><td>Variateur de fréquence</td></tr>
<tr><td>IGBT</td><td>Transistor bipolaire à grille isolée</td></tr>
<tr><td>IP</td><td>Protection contre les inﬁltrations</td></tr>
<tr><td>ILIM</td><td>Limite de courant</td></tr>
<tr><td>IINV</td><td>Courant de sortie nominal onduleur</td></tr>
<tr><td>IM,N</td><td>Courant nominal du moteur</td></tr>
<tr><td>IVLT,MAX</td><td>Courant de sortie maximal</td></tr>
<tr><td>IVLT,N</td><td>Courant nominal de sortie fourni par le variateur de fréquence</td></tr>
<tr><td>Ld</td><td>Inductance moteur axe d</td></tr>
<tr><td>Lq</td><td>Inductance moteur axe q</td></tr>
<tr><td>LCP</td><td>Panneau de commande local</td></tr>
<tr><td>LED</td><td>Diode électroluminescente</td></tr>
<tr><td>MCP</td><td>Processeur de contrôle du moteur</td></tr>
<tr><td>N.A.</td><td>Non applicable</td></tr>
<tr><td>NEMA</td><td>National Electrical Manufacturers Association</td></tr>
<tr><td>PM,N</td><td>Puissance nominale du moteur</td></tr>
<tr><td>PCB</td><td>Carte à circuits imprimés</td></tr>
<tr><td>PE</td><td>Protection par mise à la terre</td></tr>
<tr><td>PELV</td><td>Protective extra low voltage (très basse tension de protection)</td></tr>
<tr><td>PWM</td><td>Modulation de largeur d'impulsion</td></tr>
<tr><td>Rs</td><td>Résistance du stator</td></tr>
<tr><td>Régén</td><td>Bornes régénératives</td></tr>
<tr><td>tr/min</td><td>Tours par minute</td></tr>
<tr><td>RFI</td><td>Interférences de radio fréquence</td></tr>
<tr><td>SCR</td><td>Thyristor</td></tr>
<tr><td>SMPS</td><td>Alimentation à découpage</td></tr>
<tr><td>TLIM</td><td>Limite de couple</td></tr>
<tr><td>UM,N</td><td>Tension nominale du moteur</td></tr>
<tr><td>Xh</td><td>Réactance principale du moteur</td></tr>
</table>
</div>

**Tableau 1.2 Abréviations**

<span id="page-6"></span>

### 1.2.2 Entrée

#### Ordres de commande

Démarrer et arrêter le moteur raccordé à l'aide du LCP et des entrées digitales.

Les fonctions sont réparties en deux groupes.

Les fonctions du groupe 1 ont une priorité supérieure aux fonctions du groupe 2.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Groupe 1</td><td>Arrêt précis, arrêt en roue libre, arrêt précis et arrêt en roue libre, arrêt rapide, freinage CC, arrêt et [OFF]</td></tr>
<tr><td>Groupe 2</td><td>Démarrage, impulsion de démarrage, inversion, démarrage avec inversion, jogging et gel sortie</td></tr>
</table>
</div>

**Tableau 1.3 Groupes de fonctions**

Pour la conformité à l'Accord européen relatif au transport international des marchandises dangereuses par voies de navigation intérieures (ADN), se reporter à Installation conforme à ADN dans le Manuel de configuration du VLT<sup>®</sup> Midi Drive FC 280.

Le variateur de fréquence est conforme aux exigences de sauvegarde de la capacité thermique de la norme UL508C. Pour plus d'informations, se reporter au chapitre Protection thermique du moteur du Manuel de configuration du VLT<sup>®</sup> Midi Drive FC 280.

#### Normes appliquées et conformité de la fonction STO

L'utilisation de la STO sur les bornes 37 et 38 nécessite de se conformer à toutes les dispositions de sécurité, à savoir les lois, les réglementations et les directives concernées. La fonction STO intégrée est conforme aux normes suivantes :

   - CEI/EN 61508 : 2010 SIL2

   - CEI/EN 61800-5-2 : 2007 SIL2

   - CEI/EN 62061 : 2012 SILCL de SIL2

   - CEI/EN 61326-3-1 : 2008

   - EN ISO 13849-1 : 2008 catégorie 3 PL « d »

- 1.2 Définitions

### 1.2.1 Variateur de fréquence

#### Roue libre

L'arbre moteur se trouve en fonctionnement libre. Pas de couple sur le moteur.

#### IVLT,MAX

Courant maximal de sortie.

#### IVLT,N

Courant nominal de sortie fourni par le variateur de fréquence

### 1.2.3 Moteur

#### Moteur tourne

Couple généré sur l'arbre de sortie et vitesse de 0 tr/min à la vitesse max. du moteur.

#### fJOG

Fréquence du moteur lorsque la fonction jogging est activée (via les bornes digitales).

#### fM

Fréquence du moteur.

**fMAX** Fréquence moteur maximale.

#### fMIN

Fréquence moteur minimale.

#### fM,N

Fréquence nominale du moteur (données de la plaque signalétique).

#### IM

Courant moteur (effectif).

#### IM,N

Courant nominal du moteur (plaque signalétique)

#### nM,N

Vitesse nominale du moteur (données de la plaque signalétique).

#### ns

Vitesse moteur synchrone

2 × _Paramètre 1′23_ × 60 _s ns_ = _Paramètre 1′39_

#### nglissement

Glissement du moteur.

#### PM,N

#### UVLT,MAX

Tension de sortie maximale.

Puissance nominale du moteur (données de la plaque signalétique en kW ou en HP).

#### TM,N

Couple nominal (moteur).

<span id="page-7"></span>

#### UM

Tension instantanée du moteur.

#### UM,N

Tension nominale du moteur (données de la plaque signalétique).

#### Couple de décrochage

![](_img/p0007-08.png){width=294px}

![](_img/p0007-09.png){width=283px}

**Illustration 1.1 Couple de décrochage**

#### RéfMIN

Détermine la relation entre l'entrée de référence à la valeur 0 % (généralement 0 V, 0 mA, 4 mA) et la référence résultante. Valeur de référence minimale définie au paramétre 3-02 Référence minimale.

### 1.2.5 Divers

#### Entrées analogiques

Les entrées analogiques permettent de contrôler diverses fonctions du variateur de fréquence.

Il en existe deux types :

- Entrée de courant, 0-20 mA et 4-20 mA

- Entrée de tension, 0 à +10 V CC.

#### Sorties analogiques

Les sorties analogiques peuvent fournir un signal de 0-20 mA ou 4-20 mA.

#### Adaptation automatique au moteur, AMA

L'algorithme d'AMA détermine, à l'arrêt, les paramètres électriques du moteur raccordé.

#### Résistance de freinage

#### ηVLT

Le rendement du variateur de fréquence est défini comme le rapport entre la puissance dégagée et la puissance absorbée.

#### Ordre de démarrage désactivé

Ordre de démarrage désactivé faisant partie du groupe 1 d'ordres de commande. Voir le Tableau 1.3 pour en savoir plus.

La résistance de freinage est un module capable d'absorber la puissance de freinage générée lors du freinage par récupération. Cette puissance de freinage par récupération augmente la tension du circuit intermédiaire et un hacheur de freinage veille à transmettre la puissance à la résistance de freinage.

#### Caractéristique CT

Caractéristique de couple constant que l'on utilise pour toutes les applications telles que les convoyeurs à bande, les pompes volumétriques et les grues.

#### Ordre d'arrêt

Ordre d'arrêt faisant partie du groupe 1 d'ordres de commande. Voir le Tableau 1.3 pour en savoir plus.

### 1.2.4 Consignes

#### Référence analogique

Un signal transmis vers les entrées analogiques 53 ou 54 peut prendre la forme de tension ou de courant.

#### Référence binaire

Signal appliqué au port de communication série.

#### Référence prédéfinie

Référence prédéfinie réglable entre -100 % et +100 % de la plage de référence. Huit références prédéfinies peuvent être sélectionnées par l'intermédiaire des bornes digitales.

#### Référence d'impulsions

Signal impulsionnel appliqué aux entrées digitales (borne 29 ou 33).

#### RéfMAX

Détermine la relation entre l'entrée de référence à 100 % de la valeur de l'échelle complète (généralement 10 V, 20 mA) et la référence résultante. Valeur de référence maximale définie au paramétre 3-03 Réf. max..

#### Entrées digitales

Les entrées digitales permettent de contrôler diverses fonctions du variateur de fréquence.

#### Sorties digitales

Le variateur de fréquence est doté de 2 sorties à semiconducteurs qui peuvent fournir un signal 24 V CC (max. 40 mA).

#### DSP

Processeur de signal numérique.

#### ETR

Le relais thermique électronique constitue un calcul de charge thermique basé sur une charge et un temps instantanés. Il permet d'estimer la température du moteur.

#### Bus standard FC

Inclut le bus RS485 avec le protocole FC ou MC. Voir le paramétre 8-30 Protocol.

#### Initialisation

Si l'on effectue une initialisation (paramétre 14-22 Operation Mode), le variateur de fréquence revient à ses réglages par défaut.

<span id="page-8"></span>

#### Cycle d'utilisation intermittent

Une utilisation intermittente fait référence à une séquence de cycles d'utilisation. Chaque cycle est composé d'une période en charge et d'une période à vide. Le fonctionnement peut être périodique ou non périodique.

#### LCP

Le panneau de commande local constitue une interface complète de commande et de programmation du variateur. Le panneau de commande est amovible et peut être installé, à l'aide d'un kit de montage, à une distance maximale de 3 m (9,8 pi) du variateur de fréquence, par exemple dans un panneau frontal.

#### NLCP

Le panneau de commande local numérique constitue une interface de commande et de programmation du variateur de fréquence. L'affichage est numérique et le panneau sert à afficher les valeurs de process. Le NLCP n'a pas de fonction d'enregistrement ni de copie.

#### lsb

Bit de poids faible.

#### msb

Bit de poids fort.

#### MCM

Abréviation de Mille Circular Mil, unité de mesure américaine de la section de câble. 1 MCM = 0,5067 mm<sup>2</sup> .

#### Paramètres en ligne/hors ligne

Les modifications apportées aux paramètres en ligne sont activées directement après modification de la valeur de données. Appuyer sur [OK] pour activer les modifications apportées aux paramètres hors ligne.

#### Process PID

Le régulateur PID maintient les vitesse, pression et température en adaptant la fréquence de sortie à la variation de charge.

#### PCD

Données de contrôle de process.

#### Cycle de puissance

Couper le secteur jusqu'à ce que l'affichage (LCP) devienne sombre, puis mettre à nouveau sous tension.

#### Facteur de puissance

Le facteur de puissance est le rapport entre I1 et IRMS.

![](_img/p0008-25.png){width=228px}

Le facteur de puissance indique dans quelle mesure le variateur de fréquence impose une charge à l'alimentation secteur.

Plus le facteur de puissance est bas, plus l'IRMS est élevé pour la même performance en kW.

_IRMS_ = _I_ 12 + _I_ 25 + _I_ 27 + .. + _I_ 2 _n_

En outre, un facteur de puissance élevé indique que les différentes harmoniques de courant sont faibles. Les bobines CC intégrées génèrent un facteur de puissance élevé, ce qui minimise la charge imposée à l'alimentation secteur.

#### Entrée impulsions/codeur incrémental

Générateur externe d'impulsions digitales utilisé pour fournir un retour sur la vitesse du moteur. Le codeur est utilisé dans des applications qui nécessitent une grande précision de la commande de vitesse.

#### RCD

Relais de protection différentielle.

#### Process

Enregistrement des réglages des paramètres dans quatre process. Basculement entre les 4 process et modification d'un process pendant qu'un autre est actif.

#### SFAVM

Sigle correspondant au type de modulation appelé Stator Flux oriented Asynchronous Vector Modulation, c'est-à-dire modulation vectorielle asynchrone à flux statorique orienté.

#### Compensation du glissement

Le variateur de fréquence compense le glissement du moteur en augmentant la fréquence en fonction de la charge du moteur mesurée, la vitesse du moteur restant ainsi quasiment constante.

#### Contrôleur logique avancé (SLC)

Le SLC est une séquence d'actions définies par l'utilisateur exécutées lorsque les événements associés définis par l'utilisateur sont évalués comme étant VRAI par le contrôleur logique avancé (groupe de paramètres 13-** Logique avancée).

#### STW

Mot d'état

#### THD

La distorsion harmonique totale indique la contribution totale des harmoniques.

#### Thermistance

Résistance dépendant de la température placée à l'endroit où la température est surveillée (variateur de fréquence ou moteur).

#### Arrêt

État résultant de situations de panne, p. ex. en cas de surtension du variateur de fréquence ou lorsque celui-ci protège le moteur, le process ou le mécanisme. Le redémarrage est impossible tant que l'origine de la panne n'a pas été résolue ; l'état de déclenchement est annulé par un reset ou, dans certains cas, grâce à un reset programmé automatiquement. Ne pas utiliser l'alarme à des fins de sécurité des personnes.

#### Alarme verrouillée

État résultant de situations de panne lorsque le variateur de fréquence assure sa propre protection et nécessitant une intervention physique, p. ex. si la sortie du variateur fait l'objet d'un court-circuit. Un déclenchement verrouillé

<span id="page-9"></span>

peut être annulé par coupure de l'alimentation secteur, résolution de l'origine de la panne et reconnexion du variateur de fréquence. Le redémarrage est impossible tant que l'état de déclenchement n'a pas été annulé par un reset ou, dans certains cas, grâce à un reset programmé automatiquement. Ne pas utiliser l'alarme verrouillée à des fins de sécurité des personnes.

#### Caractéristique VT

Caractéristique de couple variable que l'on utilise pour les pompes et les ventilateurs.

#### VVC<sup>+</sup>

Si on la compare au contrôle standard de proportion tension/fréquence, la commande vectorielle de tension (VVC<sup>+</sup> ) améliore la dynamique et la stabilité, à la fois lorsque la référence de vitesse est modifiée et lorsqu'elle est associée au couple de charge.

## 60 ° AVM

Fait référence au type de modulation appelé 60° Asynchronous Vector Modulation, c'est-à-dire modulation vectorielle asynchrone.

<span id="page-10"></span>

## 1.3 Câblage électrique - câbles de commande

### 1.3.1 Vue d'ensemble

![](_img/p0010-05.png){width=639px}

![](_img/p0010-06.png){width=263px}

*Illustration 1.2 Dessin schématique du câblage de base*

A = analogique, D = digitale

- 1) Le hacheur de freinage intégré n'est disponible que sur les unités triphasées.

- 2) La borne 53 peut également servir d'entrée digitale.

- 3) Le commutateur S801 (borne du bus) peut être utilisé pour permettre la terminaison sur le port RS485 (bornes 68 et 69).

- 4) Se reporter au chapitre 6 Safe Torque Off (STO) du manuel d'utilisation pour le bon câblage de la fonction STO.

<span id="page-11"></span>

Les câbles de commande très longs et les signaux analogiques peuvent, dans de rares cas, provoquer des boucles de mise à la terre de 50/60 Hz, en raison du bruit provenant des câbles de l'alimentation secteur. Dans ce cas, rompre le blindage ou insérer un condensateur de 100 nF entre le blindage et le châssis.

Connecter les entrées et sorties digitales et analogiques séparément aux entrées communes (borne 55) du variateur de fréquence afin d'éviter que les courants de terre des deux groupes n'affectent d'autres groupes. Par exemple, la commutation sur l'entrée digitale peut troubler le signal d'entrée analogique.

#### Polarité d'entrée des bornes de commande

![](_img/p0011-06.png){width=294px}

**Illustration 1.3 PNP (source)**

**AVIS!**

**Les câbles de commande doivent être blindés/armés.**

Voir le chapitre Utilisation de câbles de commande blindés du Manuel de configuration pour la terminaison correcte des câbles de commande.

![](_img/p0011-11.png){width=308px}

**Illustration 1.5 Mise à la terre des câbles de commande blindés/armés**

### 1.3.2 Marche/arrêt

Borne 18 = Paramétre 5-10 E.digit.born.18 [8] Démarrage. Borne 27 = Paramétre 5-12 E.digit.born.27 [0] Inactif (Lâchage par défaut)

**Illustration 1.4 NPN (dissipateur)**

<span id="page-12"></span>

![](_img/p0012-03.png){width=291px}

**Illustration 1.6 Marche/arrêt**

### 1.3.3 Marche/arrêt par impulsion

Borne 18 = Paramétre 5-10 E.digit.born.18 [9] Impulsion démarrage.

Borne 27 = Paramétre 5-12 E.digit.born.27 [6] Arrêt NF.

![](_img/p0012-08.png){width=307px}

### 1.3.4 Accélération/décélération

#### Bornes 29/32 = Accélération/décélération

Borne 18 = Paramétre 5-10 E.digit.born.18 [9] Démarrage (par défaut).

Borne 27 = Paramétre 5-12 E.digit.born.27 [19] Gel référence.

Borne 29= Paramétre 5-13 E.digit.born.29 [21] Accélération.

Borne 32 = Paramétre 5-14 E.digit.born.32 [22] Décélération.

![](_img/p0012-15.png){width=156px}

**Illustration 1.8 Accélération/décélération**

### 1.3.5 Référence du potentiomètre

#### Référence de tension via un potentiomètre

Source de référence 1 = [1] Entrée ANA 53 (par défaut).

Borne 53, basse tension = 0 V.

Borne 53, haute tension = 10 V.

Borne 53, ret./réf. bas. = 0 Hz.

Borne 53, ret./réf. haut = 50 Hz.

Paramétre 6-19 Terminal 53 mode = [1] Tension.

**Illustration 1.7 Marche/arrêt par impulsion**

<span id="page-13"></span>

![](_img/p0013-03.png){width=308px}

**Illustration 1.9 Référence du potentiomètre**

<span id="page-14"></span>
