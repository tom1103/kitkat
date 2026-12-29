# 1 Introduction

## 1.1 Objet du Manuel de configuration

Ce Manuel de configuration est destiné aux ingénieurs de projets et systèmes, aux consultants en conception et aux experts en applications et produits. Les informations techniques fournies permettent de comprendre les capacités du variateur de fréquence pour intégration dans des systèmes de contrôle et de surveillance de moteur. Les détails décrits concernent le fonctionnement, les exigences et les recommandations pour l'intégration dans un système. Les informations sont fournies pour les caractéristiques de puissance d'entrée, la sortie de commande du moteur et les conditions de fonctionnement ambiantes du variateur de fréquence.

## 1.3 Définitions

### 1.3.1 Variateur de fréquence

#### Roue libre

L'arbre moteur se trouve en fonctionnement libre. Pas de couple sur le moteur.

#### IVLT,MAX

Courant maximal de sortie.

#### IVLT,N

Courant nominal de sortie fourni par le variateur de fréquence

#### UVLT,MAX

Tension de sortie maximale.

#### Sont aussi inclus :

- les fonctions de sécurité ;

### 1.3.2 Entrée

- la surveillance de la condition de panne ;

- des rapports d'état opérationnels ;

- les fonctionnalités de communication série ;

- les options et fonctions programmables.

Les détails de conception tels que les exigences du site, les câbles, les fusibles, le câblage de commande, la taille et le poids des unités et d'autres informations critiques nécessaires à la planification de l'intégration au système sont également donnés.

La consultation des informations détaillées du produit permet, lors de la conception, de développer un système optimal en termes de fonctionnalité et d'efficacité.

VLT<sup>®</sup> est une marque déposée.

## 1.2 Ressources supplémentaires

Ressources disponibles pour comprendre l'utilisation et la programmation du variateur de fréquence :

- Le Manuel d'utilisation du VLT<sup>®</sup> Midi Drive FC 280 contient des informations sur l'installation, la mise en service, l'application et la maintenance du variateur de fréquence.

- Le Guide de programmation du VLT<sup>®</sup> Midi Drive FC 280 fournit des informations sur la programmation et comporte une description complète des paramètres.

Des publications et des manuels supplémentaires sont disponibles auprès de Danfoss. Consulter [drives.danfoss.com/knowledge-center/technical-documen-](http://drives.danfoss.com/knowledge-center/technical-documentation/) [tation/ pour en obtenir la liste.](http://drives.danfoss.com/knowledge-center/technical-documentation/)

#### Ordres de commande

Démarrer et arrêter le moteur raccordé à l'aide du LCP et des entrées digitales.

Les fonctions sont réparties en deux groupes.

Les fonctions du groupe 1 ont une priorité supérieure aux fonctions du groupe 2.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Groupe 1</td><td>Arrêt précis, arrêt roue libre et réinitialisation, arrêt précis et arrêt en roue libre, arrêt rapide, freinage CC, arrêt et [Oﬀ]</td></tr>
<tr><td>Groupe 2</td><td>Démarrage, impulsion de démarrage, inversion, démarrage avec inversion, jogging et gel sortie</td></tr>
</table>
</div>

**Tableau 1.1 Groupes de fonctions**

### 1.3.3 Moteur

#### Moteur tourne

Couple généré sur l'arbre de sortie et vitesse de 0 tr/min à la vitesse max. du moteur.

#### fJOG

Fréquence du moteur lorsque la fonction jogging est activée (via les bornes digitales ou le bus).

#### fM

Fréquence du moteur.

#### fMAX

Fréquence maximale du moteur.

#### fMIN

Fréquence minimale du moteur.

#### fM,N

Fréquence nominale du moteur (données de la plaque signalétique).

#### IM

Courant du moteur (effectif).

<span id="page-8"></span>

#### IM,N

Courant nominal du moteur (données de la plaque signalétique).

#### nM,N

Vitesse nominale du moteur (données de la plaque signalétique).

#### ns

Vitesse moteur synchrone.

2 × _Paramètre 1′23_ × 60 _s ns_ = _Paramètre 1′39_

#### nglissement

Glissement du moteur.

#### PM,N

Puissance nominale du moteur (données de la plaque signalétique en kW ou en HP).

#### TM,N

Couple nominal (moteur).

#### UM

Tension instantanée du moteur.

#### UM,N

Tension nominale du moteur (données de la plaque signalétique).

#### Couple de décrochage

![](_img/p0008-21.png){width=294px}

![](_img/p0008-22.png){width=268px}

**Illustration 1.1 Couple de décrochage**

### 1.3.4 Consignes

#### Référence analogique

Un signal transmis vers les entrées analogiques 53 ou 54 peut prendre la forme de tension ou de courant.

#### Référence binaire

Signal appliqué via le port de communication série.

#### Référence prédéfinie

Référence prédéfinie réglable entre -100 % et +100 % de la plage de référence. Huit références prédéfinies peuvent être sélectionnées par l'intermédiaire des bornes digitales. 4 références prédéfinies peuvent être sélectionnées par l'intermédiaire du bus

#### Référence d'impulsions

Signal impulsionnel appliqué aux entrées digitales (borne 29 ou 33).

#### RéfMAX

Détermine la relation entre l'entrée de référence à 100 % de la valeur de l'échelle complète (généralement 10 V, 20 mA) et la référence résultante. Valeur de référence maximale définie au paramétre 3-03 Réf. max..

#### RéfMIN

Détermine la relation entre l'entrée de référence à la valeur 0 % (généralement 0 V, 0 mA, 4 mA) et la référence résultante. Valeur de référence minimum définie au paramétre 3-02 Référence minimale.

### 1.3.5 Divers

#### Entrées analogiques

Les entrées analogiques permettent de contrôler diverses fonctions du variateur de fréquence.

Il en existe 2 types :

- Entrée de courant : 0-20 mA et 4-20 mA.

- Entrée de tension : 0-10 V CC.

#### Sorties analogiques

Les sorties analogiques peuvent fournir un signal de 0-20 mA ou 4-20 mA.

#### Adaptation automatique au moteur, AMA

#### ηVLT

Le rendement du variateur de fréquence est défini comme le rapport entre la puissance dégagée et la puissance absorbée.

#### Ordre de démarrage désactivé

Ordre de démarrage désactivé faisant partie du groupe 1 d'ordres de commande. Voir le Tableau 1.1 pour en savoir plus.

#### Ordre d'arrêt

Ordre d'arrêt faisant partie du groupe 1 d'ordres de commande. Voir le Tableau 1.1 pour en savoir plus.

L'algorithme d'AMA détermine, à l'arrêt, les paramètres électriques du moteur raccordé.

#### Résistance de freinage

La résistance de freinage est un module capable d'absorber la puissance de freinage générée lors du freinage par récupération. Cette puissance de freinage par récupération augmente la tension du circuit intermédiaire et un hacheur de freinage veille à transmettre la puissance à la résistance de freinage.

#### Caractéristiques de couple constant

Caractéristiques de couple constant que l'on utilise pour toutes les applications telles que les convoyeurs à bande, les pompes volumétriques et les grues.

<span id="page-9"></span>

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

#### Cycle d'utilisation intermittent

Une utilisation intermittente fait référence à une séquence de cycles d'utilisation. Chaque cycle est composé d'une période en charge et d'une période à vide. Le fonctionnement peut être périodique ou non périodique.

#### LCP

Le panneau de commande local constitue une interface complète de commande et de programmation du variateur. Le LCP est amovible. Grâce à l'option du kit d'installation, le LCP peut être installé à une distance maximale de 3 m (9,8 pi) du variateur de fréquence sur un panneau frontal.

#### NLCP

Le panneau de commande local numérique constitue une interface de commande et de programmation du variateur de fréquence. L'affichage est numérique et le panneau sert à afficher les valeurs de process. Le NLCP n'a pas de fonction d'enregistrement ni de copie.

#### GLCP

Le panneau de commande local graphique constitue une interface de commande et de programmation du variateur de fréquence. L'affichage est graphique et le panneau sert à afficher les valeurs de process. Le GLCP a des fonctions d'enregistrement et de copie.

#### lsb

Bit de poids faible.

#### msb

Bit de poids fort.

#### MCM

Abréviation de Mille Circular Mil, unité de mesure américaine de la section de câble. 1 MCM = 0,5067 mm<sup>2</sup> .

#### Paramètres en ligne/hors ligne

Les modifications apportées aux paramètres en ligne sont activées directement après modification de la valeur de données. Pour activer les modifications apportées aux paramètres hors ligne, appuyer sur [OK].

#### Process PID

Le régulateur PID maintient la vitesse, la pression et la température en adaptant la fréquence de sortie à la variation de charge.

#### PCD

Données de contrôle de process.

#### CFP

Correction du facteur de puissance.

#### Cycle de puissance

Couper le secteur jusqu'à ce que l'affichage (LCP) devienne sombre, puis mettre à nouveau sous tension.

#### Facteur de puissance

Le facteur de puissance est le rapport entre I1 et IRMS.

3 _x U x I_ 1 _cos_ ϕ1 _Facteur de puissance_ = 3 _x U x IRMS_

Pour les variateurs de fréquence FC 280, cosϕ1 = 1, par conséquent :

![](_img/p0009-43.png){width=228px}

Le facteur de puissance indique dans quelle mesure le variateur de fréquence impose une charge à l'alimentation secteur.

Plus le facteur de puissance est bas, plus l'IRMS est élevé pour la même performance en kW.

![](_img/p0009-46.png){width=159px}

En outre, un facteur de puissance élevé indique que les différentes harmoniques de courant sont faibles. Les bobines CC intégrées (T2/T4) et le CFP (S2) génèrent un facteur de puissance élevé, ce qui minimise la charge imposée à l'alimentation secteur.

#### Entrée impulsions/codeur incrémental

Générateur externe d'impulsions digitales utilisé pour fournir un retour sur la vitesse du moteur. Le codeur est utilisé dans des applications qui nécessitent une grande précision de la commande de vitesse.

#### RCD

Relais de protection différentielle.

#### Configuration

Enregistrement des réglages des paramètres dans 4 process. Basculement entre les 4 process et modification d'un process pendant qu'un autre est actif.

#### SFAVM

Sigle correspondant au type de modulation appelé Stator Flux oriented Asynchronous Vector Modulation, c'est-à-dire modulation vectorielle asynchrone à flux statorique orienté.

<span id="page-10"></span>

#### Compensation du glissement

Le variateur de fréquence compense le glissement du moteur en augmentant la fréquence en fonction de la charge du moteur mesurée, la vitesse du moteur restant ainsi quasiment constante.

#### Contrôleur logique avancé (SLC)

Le SLC est une séquence d'actions définies par l'utilisateur exécutées lorsque les événements associés définis par l'utilisateur sont évalués comme étant VRAI par le contrôleur logique avancé (groupe de paramètres 13-** Logique avancée).

#### STW

lorsque la référence de vitesse est modifiée et lorsqu'elle est associée au couple de charge.

**60** ° **AVM**

Fait référence au type de modulation appelé 60° Asynchronous Vector Modulation, c'est-à-dire modulation vectorielle asynchrone.

## 1.4 Version de document et de logiciel

Ce manuel est régulièrement révisé et mis à jour. Toutes les suggestions d'amélioration sont les bienvenues. Le Tableau 1.2 indique la version du document et la version logicielle correspondante.

Mot d'état

#### THD

La distorsion harmonique totale indique la contribution totale des harmoniques.

#### Thermistance

Résistance dépendant de la température placée à l'endroit où la température est surveillée (variateur de fréquence ou moteur).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Édition</strong></th><th><strong>Remarques</strong></th><th><strong>Version logiciel</strong></th></tr>
<tr><td>MG07B3</td><td><sup>Plus d'informations pour la mise à jour</sup> de POWERLINK et du logiciel.</td><td>1.3</td></tr>
</table>
</div>

**Tableau 1.2 Version de document et de logiciel**

## 1.5 Homologations et certifications

#### Arrêt

L'arrêt est un état résultant de situations de panne. Exemples de situations de panne :

- Le variateur de fréquence est soumis à une surtension.

- Le variateur de fréquence protège le moteur, le process ou le mécanisme.

Le redémarrage est impossible tant que l'origine de la panne n'a pas été résolue ; l'état de déclenchement est annulé par un reset ou, dans certains cas, grâce à un reset programmé automatiquement. Ne pas utiliser l'alarme à des fins de sécurité des personnes.

#### Alarme verrouillée

L'alarme verrouillée est un état résultant de situations de panne lorsque le variateur de fréquence assure sa propre protection et nécessitant une intervention physique, p. ex. lorsqu'un court-circuit à la sortie déclenche une alarme verrouillée. Un déclenchement verrouillé peut être annulé par coupure de l'alimentation secteur, résolution de l'origine de la panne et reconnexion du variateur de fréquence. Le redémarrage est impossible tant que l'état d'arrêt n'a pas été annulé par un reset ou, dans certains cas, grâce à un reset programmé automatiquement. Ne pas utiliser l'alarme verrouillée à des fins de sécurité des personnes.

#### Caractéristiques de couple variable

Caractéristiques de couple variable que l'on utilise pour les pompes et les ventilateurs.

#### VVC<sup>+</sup>

Si on la compare au contrôle standard de proportion tension/fréquence, la commande vectorielle de tension (VVC<sup>+</sup> ) améliore la dynamique et la stabilité, à la fois

Les variateurs de fréquence ont été conçus conformément aux directives décrites dans cette section.

### 1.5.1 Marquage CE

Le marquage CE (Communauté européenne) indique que le fabricant du produit se conforme à toutes les directives CE applicables.

Les directives UE applicables à la conception et à la fabrication des variateurs de fréquence sont les suivantes :

- Directive basse tension

- Directive CEM

- Directive machines (pour les unités avec fonction de sécurité intégrée)

Le marquage CE est destiné à éliminer les barrières techniques au libre-échange entre les états de la CE et de l'EFTA à l'intérieur de l'ECU. Le marquage CE ne fournit aucune information sur la qualité du produit. Les spécifications techniques ne peuvent pas être déduites du marquage CE.

### 1.5.2 Directive basse tension

Les variateurs de fréquence sont classés comme des composants électroniques et doivent porter le marquage CE conformément à la directive basse tension. La directive s'applique à tous les appareils électriques utilisés dans les plages de tension allant de 50 à 1000 V CA et de 75 à 1500 V CC.

La directive précise que la conception de l'équipement doit garantir la sécurité et la santé des personnes ainsi que

<span id="page-11"></span>

celle du bétail et préserver le matériel si l'équipement est correctement installé, entretenu et utilisé conformément à l'usage prévu. Le marquage CE de Danfoss est conforme à la directive basse tension et Danfoss fournit une déclaration de conformité à la demande.

### 1.5.3 Directive CEM

La compatibilité électromagnétique (CEM) signifie que les interférences électromagnétiques entre les appareils n'altèrent pas leurs performances. Les conditions de base relatives à la protection de la Directive CEM 2014/30/UE indiquent que les dispositifs qui génèrent des interférences électromagnétiques (EMI) ou dont le fonctionnement peut être affecté par les EMI, doivent être conçus pour limiter la génération d'interférences électromagnétiques et doivent présenter un degré d'immunité adapté vis-à-vis des EMI lorsqu'ils sont correctement installés, entretenus et utilisés conformément à l'usage prévu.

Un variateur de fréquence peut être utilisé seul ou intégré à une installation plus complexe. Dans ces deux cas, les dispositifs doivent porter le marquage CE. Les systèmes ne doivent pas porter le marquage CE mais doivent être conformes aux conditions relatives à la protection de base de la directive CEM.

Le numéro ECCN est indiqué dans les documents fournis avec le variateur de fréquence.

En cas de réexportation, il incombe à l'exportateur de veiller au respect des réglementations sur le contrôle d'exportation en vigueur.

## 1.6 Sécurité

Les variateurs de fréquence contiennent des composants haute tension et peuvent causer des blessures mortelles en cas de mauvaise manipulation. Seul du personnel qualifié est autorisé à installer et utiliser cet équipement. Avant toute réparation, couper d'abord l'alimentation du variateur de fréquence et attendre la durée indiquée que l'énergie électrique stockée se dissipe.

Consulter le Manuel d'utilisation fourni avec l'appareil et disponible en ligne concernant :

- le temps de décharge ;

- les consignes de sécurité et avertissements détaillés.

Il convient de respecter rigoureusement les précautions et consignes de sécurité pour garantir une exploitation sûre du variateur de fréquence.

### 1.5.4 Conformité UL

#### Homologué UL

**Illustration 1.2 UL**

#### Normes appliquées et conformité de la fonction STO

L'utilisation de la STO sur les bornes 37 et 38 nécessite de se conformer à toutes les dispositions de sécurité, à savoir les lois, les réglementations et les directives concernées. La fonction STO intégrée est conforme aux normes suivantes :

- CEI/EN 61508:2010, SIL2

- CEI/EN 61800-5-2:2007, SIL2

- CEI/EN 62061:2015, SILCL de SIL2

- EN ISO 13849-1:2015 Catégorie 3 PL d

Les variateurs de fréquence peuvent être soumis à des réglementations régionales et/ou nationales sur le contrôle d'exportation.

Un numéro ECCN est utilisé pour classer tous les variateurs de fréquence soumis à des réglementations sur le contrôle d'exportation.

<span id="page-12"></span>
