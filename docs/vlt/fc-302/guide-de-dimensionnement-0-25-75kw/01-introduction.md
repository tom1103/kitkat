# 1 Introduction

## 1.1 Objet du Manuel de configuration

Le Manuel de configuration donne les informations requises pour intégrer le variateur de fréquence dans diverses applications.

VLT<sup>®</sup> est une marque déposée.

## 1.2 Ressources supplémentaires

## 1.3 Abréviations, symboles et conventions

#### Conventions

Les listes numérotées correspondent à des procédures. Les listes à puce indiquent d'autres informations et décrivent des illustrations.

Les textes en italique indiquent :

- des références croisées

- lien

D'autres ressources sont disponibles pour bien comprendre les fonctions avancées et la programmation des variateurs de fréquence ainsi que le respect des directives.

- Le Manuel d'utilisation vise à fournir des informations détaillées sur l'installation et la mise en marche du variateur de fréquence.

- Le Guide de programmation fournit de plus amples détails sur la gestion des paramètres et donne de nombreux exemples d'applications.

- Le Manuel d'utilisation de l'Absence sûre du couple VLT<sup>®</sup> décrit comment utiliser les applications de sécurité fonctionnelle des variateurs de fréquence Danfoss.

- Des publications et des manuels supplémentaires sont disponibles auprès de Danfoss. Consulter le [danfoss.com/Product/Literature/Technical](http://danfoss.com/Product/Literature/Technical+Documentation.htm) [+Documentation.htm pour en obtenir la liste.](http://danfoss.com/Product/Literature/Technical+Documentation.htm)

- La présence d'équipements optionnels peut changer certaines des procédures décrites. Veiller à lire les instructions fournies avec ces options pour en connaître les exigences spécifiques.

Contacter un fournisseur Danfoss ou consulter le site [www.danfoss.com pour obtenir des informations complé-](http://www.danfoss.com) mentaires.

- note de bas de page

- nom de paramètre, nom de groupe de paramètres, option de paramètre

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>60° AVM</td><td>Modulation vectorielle asynchrone 60°</td></tr>
<tr><td>A</td><td>Ampère</td></tr>
<tr><td>CA</td><td>Courant alternatif</td></tr>
<tr><td>AD</td><td>Rejet d'air</td></tr>
<tr><td>AI</td><td>Entrée analogique</td></tr>
<tr><td>AMA</td><td>Adaptation automatique au moteur</td></tr>
<tr><td>AWG</td><td>Calibre américain des fils</td></tr>
<tr><td>°C</td><td>Degrés Celsius</td></tr>
<tr><td>CD</td><td>Décharge constante</td></tr>
<tr><td>CM</td><td>Mode commun</td></tr>
<tr><td>TC</td><td>Couple constant</td></tr>
<tr><td>CC</td><td>Courant continu</td></tr>
<tr><td>DI</td><td>Entrée digitale</td></tr>
<tr><td>DM</td><td>Mode différentiel</td></tr>
<tr><td>D-TYPE</td><td>Dépend du variateur</td></tr>
<tr><td>CEM</td><td>Compatibilité électromagnétique</td></tr>
<tr><td>ETR</td><td>Relais thermique électronique</td></tr>
<tr><td>fJOG</td><td>Fréquence du moteur lorsque la fonction jogging est activée</td></tr>
<tr><td>fM</td><td>Fréquence du moteur</td></tr>
<tr><td>fMAX</td><td>Fréquence de sortie maximum que le variateur de fréquence applique à sa sortie</td></tr>
<tr><td>fMIN</td><td>Fréquence moteur minimale du variateur de fréquence</td></tr>
<tr><td>fM,N</td><td>Fréquence nominale du moteur</td></tr>
<tr><td>FC</td><td>Variateur de fréquence</td></tr>
<tr><td>g</td><td>Gramme</td></tr>
<tr><td>Hiperface<sup>®</sup></td><td>Hiperface<sup>®</sup> est une marque déposée de Stegmann</td></tr>
<tr><td>HP</td><td>Cheval-puissance</td></tr>
<tr><td>HTL</td><td>Impulsions du codeur HTL (10-30 V) - Haute tension logique de transistor</td></tr>
<tr><td>Hz</td><td>Hertz</td></tr>
<tr><td>IINV</td><td>Courant de sortie nominal onduleur</td></tr>
<tr><td>ILIM</td><td>Limite de courant</td></tr>
<tr><td>IM,N</td><td>Courant nominal du moteur</td></tr>
<tr><td>IVLT,MAX</td><td>Courant de sortie maximal</td></tr>
</table>
</div>

<span id="page-11"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>IVLT,N</td><td>Courant nominal de sortie fourni par le variateur de fréquence</td></tr>
<tr><td>kHz</td><td>KiloHertz</td></tr>
<tr><td>LCP</td><td>Panneau de commande local</td></tr>
<tr><td>lsb</td><td>Bit de poids faible</td></tr>
<tr><td>m</td><td>Mètre</td></tr>
<tr><td>mA</td><td>Milliampère</td></tr>
<tr><td>MCM</td><td>Mille Circular Mil</td></tr>
<tr><td>MCT</td><td>Outil de contrôle du mouvement</td></tr>
<tr><td>mH</td><td>Inductance en millihenry</td></tr>
<tr><td>min</td><td>Minute</td></tr>
<tr><td>ms</td><td>Milliseconde</td></tr>
<tr><td>msb</td><td>Bit de poids fort</td></tr>
<tr><td>ηVLT</td><td>Le rendement du variateur de vitesse est défini comme le rapport entre la puissance dégagée et la puissance absorbée</td></tr>
<tr><td>nF</td><td>Nanofarad</td></tr>
<tr><td>NLCP</td><td>Panneau de commande local numérique</td></tr>
<tr><td>Nm</td><td>Newton-mètres</td></tr>
<tr><td>ns</td><td>Vitesse du moteur synchrone</td></tr>
<tr><td>Paramètres en ligne/hors ligne</td><td>Les modifications apportées aux paramètres en ligne sont activées directement après modification de la valeur des données.</td></tr>
<tr><td>Prf,cont.</td><td>Puissance nominale de la résistance de freinage (puissance moyenne pendant le freinage continu)</td></tr>
<tr><td>PCB</td><td>Carte à circuits imprimés</td></tr>
<tr><td>PCD</td><td>Données de process</td></tr>
<tr><td>PELV</td><td>Très basse tension de protection</td></tr>
<tr><td>Pm</td><td>Puissance de sortie nominale du variateur de fréquence SE</td></tr>
<tr><td>PM,N</td><td>Puissance nominale du moteur</td></tr>
<tr><td>Moteur PM</td><td>Moteur à magnétisation permanente</td></tr>
<tr><td>Process PID</td><td>Le régulateur PID maintient les vitesse, pression, température, etc.</td></tr>
<tr><td>Rfr,nom</td><td>Valeur de résistance nominale qui garantit une puissance de freinage sur l'arbre moteur de 150 %/160 % pendant une minute</td></tr>
<tr><td>RCD</td><td>Relais de protection différentielle</td></tr>
<tr><td>Régén</td><td>Bornes régénératives</td></tr>
<tr><td>Rmin</td><td>Valeur de la résistance de freinage minimale autorisée par variateur de fréquence</td></tr>
<tr><td>RMS</td><td>Valeur quadratique moyenne</td></tr>
<tr><td>tr/min</td><td>Tours par minute</td></tr>
<tr><td>Rrec</td><td>Valeur de résistance et résistance de la résistance de freinage</td></tr>
<tr><td>s</td><td>Seconde</td></tr>
<tr><td>SFAVM</td><td>Type de modulation appelé Stator Flux oriented Asynchronous Vector Modulation (modulation vectorielle asynchrone à flux statorique orienté).</td></tr>
<tr><td>STW</td><td>Mot d'état</td></tr>
<tr><td>SMPS</td><td>Alimentation en mode commutation</td></tr>
<tr><td>THD</td><td>Distorsion harmonique totale</td></tr>
<tr><td>TLIM</td><td>Limite de couple</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>TTL</td><td>Impulsions du codeur TTL (5 V) - Logique de transistor</td></tr>
<tr><td>UM,N</td><td>Tension nominale du moteur</td></tr>
<tr><td>V</td><td>Volts</td></tr>
<tr><td>VT</td><td>Couple variable</td></tr>
<tr><td>VVC<sup>plus</sup></td><td>Commande vectorielle de tension</td></tr>
</table>
</div>

**Tableau 1.1 Abréviations**

Les symboles suivants sont utilisés dans ce document :

**AVERTISSEMENTIndique une situation potentiellement dangereuse qui peut entraîner des blessures graves ou le décès.**

**ATTENTION**

**Indique une situation potentiellement dangereuse qui peut entraîner des blessures superficielles à modérées. Ce signe peut aussi être utilisé pour mettre en garde contre des pratiques non sûres.AVIS!Indique des informations importantes, y compris des situations qui peuvent entraîner des dégâts matériels.**

## 1.4 Définitions

**Roue libre** L'arbre moteur se trouve en fonctionnement libre. Pas de couple sur le moteur. **Résistance de freinage** La résistance de freinage est un module capable d'absorber la puissance de freinage générée lors du freinage par récupération. Cette puissance de freinage par récupération augmente la tension du circuit intermédiaire et un hacheur de freinage veille à transmettre la puissance à la résistance de freinage. **Caractéristiques de couple constant (CC)** Caractéristiques de couple constant que l'on utilise pour toutes les applications telles que les convoyeurs à bande, les pompes volumétriques et les grues. **Initialisation** Si l'on effectue une initialisation (voir le par. 14-22 Mod. exploitation), le variateur de fréquence rétablit les réglages par défaut.

#### Cycle d'utilisation intermittent

Une utilisation intermittente fait référence à une séquence de cycles d'utilisation. Chaque cycle est composé d'une période en charge et d'une période à vide. Le fonctionnement peut être périodique ou non périodique.

<span id="page-12"></span>

#### Process

Enregistrement des réglages des paramètres dans quatre process. Changement d'un process à l'autre et édition d'un process pendant qu'un autre est actif.

#### Compensation du glissement

Le variateur de fréquence compense le glissement du moteur en augmentant la fréquence en fonction de la charge du moteur mesurée, la vitesse du moteur restant ainsi quasiment constante.

#### Contrôleur logique avancé (SLC)

Le SLC est une séquence d'actions définies par l'utilisateur et exécutées lorsque les événements associés définis par l'utilisateur sont évalués comme étant VRAI par le contrôleur logique avancé (Groupe de paramètres 13-** Logique avancée.

#### Bus standard FC

Inclut le bus RS-485 avec le protocole FC ou MC. Voir le par. 8-30 Protocole.

#### Thermistance

Résistance dépendant de la température placée à l'endroit où l'on souhaite surveiller la température (variateur de fréquence ou moteur).

#### Facteur de puissance

Le Facteur de puissance réelle (lambda) tient compte de toutes les harmoniques et est toujours plus petit que le Facteur de puissance (cosPhi) qui considère uniquement la première harmonique de courant et de tension.

cosϕ = PP kVAkW = UλxUλIλxxIλ cosϕ

Le CosPhi est également appelé facteur de puissance de déphasage.

Les Lambda and cosPhi sont indiqués pour les variateurs de fréquence VLT<sup>®</sup> Danfoss au chapitre 6.2.1 Alimentation secteur.

Le facteur de puissance indique dans quelle mesure le variateur de fréquence impose une charge à l'alimentation secteur.

Plus le facteur de puissance est bas, plus l'IRMS est élevé pour la même performance en kW.

En outre, un facteur de puissance élevé indique que les différents harmoniques de courant sont faibles. Tous les variateurs de fréquence Danfoss ont des bobines CC intégrés dans le circuit CC pour avoir un facteur de puissance élevé et pour réduire le THD sur l'alimentation principale.

#### Alarme

État résultant de situations de panne, p. ex. en cas de surchauffe du variateur de fréquence ou lorsque celui-ci protège le moteur, le processus ou le mécanisme. Le redémarrage est impossible tant que l'origine de la panne n'a pas été résolue ; l'état d'alarme est annulé par un reset ou, dans certains cas, grâce à un reset programmé automatiquement. L'alarme ne peut pas être utilisée à des fins de sécurité des personnes.

## 1.5 Version de document et de logiciel

Ce manuel est régulièrement révisé et mis à jour. Toutes les suggestions d'amélioration sont les bienvenues. Le Tableau 1.2 indique la version du document et la version logicielle correspondante.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Édition</strong></th><th><strong>Remarques</strong></th><th><strong>Version logiciel</strong></th></tr>
<tr><td>MG33BFxx</td><td>Remplace MG33BExx</td><td>6.72</td></tr>
</table>
</div>

#### Alarme verrouillée

État résultant de situations de panne lorsque le variateur de fréquence assure sa propre protection et nécessitant une intervention physique, p. ex. si la sortie du variateur fait l'objet d'un court-circuit. Une alarme verrouillée peut être annulée en coupant l'alimentation secteur, en trouvant l'origine de la panne et en reconnectant le variateur de fréquence. Le redémarrage est impossible tant que l'état d'alarme n'a pas été annulé par un reset ou, dans certains cas, grâce à un reset programmé automatiquement. L'alarme ne peut pas être utilisée à des fins de sécurité des personnes.

**Tableau 1.2 Version de document et de logiciel**

#### Caractéristiques de couple variable (CV)

Caractéristiques de couple variable que l'on utilise pour les pompes et les ventilateurs.

<span id="page-13"></span>

## 1.6 Indications de conformité

Les variateurs de fréquence ont été conçus conformément aux directives décrites dans cette section.

### 1.6.1 Marquage CE

Le marquage CE (Communauté européenne) indique que le fabricant du produit se conforme à toutes les directives CE applicables. Les 3 directives de l'UE applicables à la conception et à la fabrication de variateurs de fréquence sont la directive basse tension, la directive CEM et (pour les dispositifs dotés d'une fonction de sécurité intégrée) la directive sur les machines.

Le marquage CE est destiné à éliminer les barrières techniques au libre-échange entre les états de la CE et de l'EFTA à l'intérieur de l'ECU. Il ne fournit aucune information sur la qualité du produit. Les spécifications techniques ne peuvent pas être déduites du marquage CE.

#### 1.6.1.1 Directive basse tension

Les variateurs de fréquence sont classés comme des composants électroniques et doivent porter le marquage CE conformément à la directive basse tension. La directive s'applique à tous les appareils électriques utilisés dans les plages de tension allant de 50 à 1 000 V CA et de 75 à 1 600 V CC.

La directive précise que la conception de l'équipement doit garantir la sécurité et la santé des personnes ainsi que celle du bétail et préserver le matériel si l'équipement est correctement installé, entretenu et utilisé conformément à l'usage prévu. Danfoss Le marquage CE est conforme à la directive basse tension et fournit un certificat de conformité à la demande.

Un variateur de fréquence peut être utilisé seul ou intégré à une installation plus complexe. Les dispositifs utilisés seuls ou intégrés à un système doivent porter le marquage CE. Les systèmes ne doivent pas porter le marquage CE mais doivent être conformes aux conditions relatives à la protection de base de la directive CEM.

#### 1.6.1.3 Directive machine

Les variateurs de fréquence sont classés comme composants électroniques conformément à la directive basse tension. Les variateurs de fréquence dotés d'une fonction de sécurité intégrée doivent toutefois être conformes à la directive sur les machines 2006/42/CE. Les variateurs de fréquence sans fonction de sécurité ne sont pas concernés par cette directive. Si un variateur de fréquence est intégré au système de machines, Danfoss précise les règles de sécurité applicables au variateur de fréquence.

La directive machine 2006/42/CE concerne les machines composées d'un ensemble de composants ou de dispositifs interconnectés dont au moins un est capable de mouvements mécaniques. La directive précise que la conception de l'équipement doit garantir la sécurité et la santé des personnes ainsi que celle du bétail et préserver le matériel si l'équipement est correctement installé, entretenu et utilisé conformément à l'usage prévu.

Lorsque les variateurs de fréquence sont utilisés sur des machines comportant au moins une pièce mobile, le fabricant de la machine doit fournir une déclaration précisant la conformité avec toutes les lois et mesures de sécurité applicables. Danfoss Les étiquettes CE sont conformes à la directive machine pour les variateurs de fréquence avec fonction de sécurité intégrée et fournit une déclaration de conformité à la demande.

### 1.6.2 Conformité UL

#### 1.6.1.2 Directive CEM

#### Homologué UL

La compatibilité électromagnétique (CEM) signifie que les interférences électromagnétiques entre les appareils n'altèrent pas leurs performances. Les conditions de base relatives à la protection de la Directive CEM 2004/108/CE indiquent que les dispositifs qui génèrent des interférences électromagnétiques (EMI) ou dont le fonctionnement peut être affecté par les EMI, doivent être conçus pour limiter la génération d'interférences électromagnétiques et doivent présenter un degré d'immunité adapté vis-à-vis des EMI lorsqu'ils sont correctement installés, entretenus et utilisés conformément à l'usage prévu.

**Illustration 1.1 UL**

**AVIS!**

**Les variateurs de fréquence présentant une protection de type T7 (525-690 V) ne sont pas certifiés UL.**

Le variateur de fréquence est conforme aux exigences de sauvegarde de la capacité thermique de la norme UL508C. Pour plus d'informations, se reporter au chapitre Protection thermique du moteur du Manuel de configuration.

<span id="page-14"></span>

### 1.6.3 Conformité C-Tick

### 1.6.4 Conformité marine

Pour la conformité à l'Accord européen relatif au transport international des marchandises dangereuses par voies de navigation intérieures (ADN), se reporter à chapitre 9.8.3 Installation selon les critères ADN.

## 1.7 Instruction de mise au rebut

Ne pas jeter d'équipement contenant des composants électriques avec les ordures ménagères. Il doit être collecté séparément conformément à la législation locale en vigueur.

**Tableau 1.3 Instruction de mise au rebut**

## 1.8 Sécurité

Les variateurs de fréquence contiennent des composants haute tension et peuvent causer des blessures mortelles en cas de mauvaise manipulation. L'installation et l'exploitation de l'équipement ne doivent être effectuées que par des techniciens formés. Avant toute réparation, couper d'abord l'alimentation du variateur de fréquence et attendre le temps indiqué afin que l'énergie électrique stockée se dissipe.

Consulter le Manuel d'utilisation fourni avec l'appareil et disponible en ligne concernant :

- le temps de décharge et

- les consignes de sécurité et avertissements détaillés.

Il convient de respecter rigoureusement les précautions et consignes de sécurité pour garantir une exploitation sûre du variateur de fréquence.

<span id="page-15"></span>
