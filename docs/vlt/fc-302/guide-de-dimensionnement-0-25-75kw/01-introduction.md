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

|60°AVM|Modulation vectorielle asynchrone 60°|
|---|---|
|A|Ampère|
|CA|Courant alternatif|
|AD|Rejet d'air|
|AI|Entrée analogique|
|AMA|Adaptation automatique au moteur|
|AWG|Calibre américain des fils|
|°C|Degrés Celsius|
|CD|Décharge constante|
|CM|Mode commun|
|TC|Couple constant|
|CC|Courant continu|
|DI|Entrée digitale|
|DM|Mode différentiel|
|D-TYPE|Dépend du variateur|
|CEM|Compatibilité électromagnétique|
|ETR|Relais thermique électronique|
|fJOG|Fréquence du moteur lorsque la fonction<br>joggingest activée|
|fM|Fréquence du moteur|
|fMAX|Fréquence de sortie maximum que le variateur<br>de fréquence applique à sa sortie|
|fMIN|Fréquence moteur minimale du variateur de<br>fréquence|
|fM,N|Fréquence nominale du moteur|
|FC|Variateur de fréquence|
|g|Gramme|
|Hiperface<sup>®</sup>|Hiperface<sup>®</sup>est une marque déposée de<br>Stegmann|
|HP|Cheval-puissance|
|HTL|Impulsions du codeur HTL (10-30 V) - Haute<br>tension logique de transistor|
|Hz|Hertz|
|IINV|Courant de sortie nominal onduleur|
|ILIM|Limite de courant|
|IM,N|Courant nominal du moteur|
|IVLT,MAX|Courant de sortie maximal|

<span id="page-11"></span>

|IVLT,N|Courant nominal de sortie fourni par le<br>variateur de fréquence|
|---|---|
|kHz|KiloHertz|
|LCP|Panneau de commande local|
|lsb|Bit depoids faible|
|m|Mètre|
|mA|Milliampère|
|MCM|Mille Circular Mil|
|MCT|Outil de contrôle du mouvement|
|mH|Inductance en millihenry|
|min|Minute|
|ms|Milliseconde|
|msb|Bit depoids fort|
|ηVLT|Le rendement du variateur de vitesse est<br>défini comme le rapport entre la puissance<br>dégagée et lapuissance absorbée|
|nF|Nanofarad|
|NLCP|Panneau de commande local numérique|
|Nm|Newton-mètres|
|ns|Vitesse du moteur synchrone|
|Paramètres en<br>ligne/hors ligne|Les modifications apportées aux paramètres<br>en ligne sont activées directement après<br>modification de la valeur des données.|
|Prf,cont.|Puissance nominale de la résistance de<br>freinage (puissance moyenne pendant le<br>freinage continu)|
|PCB|Carte à circuits imprimés|
|PCD|Données de process|
|PELV|Très basse tension deprotection|
|Pm|Puissance de sortie nominale du variateur de<br>fréquence SE|
|PM,N|Puissance nominale du moteur|
|Moteur PM|Moteur à magnétisation permanente|
|Process PID|Le régulateur PID maintient les vitesse,<br>pression, température, etc.|
|Rfr,nom|Valeur de résistance nominale qui garantit une<br>puissance de freinage sur l'arbre moteur de<br>150 %/160 %pendant une minute|
|RCD|Relais deprotection différentielle|
|Régén|Bornes régénératives|
|Rmin|Valeur de la résistance de freinage minimale<br>autoriséepar variateur de fréquence|
|RMS|Valeur quadratique moyenne|
|tr/min|Tours par minute|
|Rrec|Valeur de résistance et résistance de la<br>résistance de freinage|
|s|Seconde|
|SFAVM|Type de modulation appelé Stator Flux<br>oriented Asynchronous Vector Modulation<br>(modulation vectorielle asynchrone à flux<br>statorique orienté).|
|STW|Mot d'état|
|SMPS|Alimentation en mode commutation|
|THD|Distorsion harmonique totale|
|TLIM|Limite de couple|

|TTL|Impulsions du codeur TTL (5 V) - Logique de|
|---|---|
||transistor|
|UM,N|Tension nominale du moteur|
|V|Volts|
|VT|Couple variable|
|VVC<sup>plus</sup>|Commande vectorielle de tension|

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

|**Édition**|**Remarques**|**Version logiciel**|
|---|---|---|
|MG33BFxx|Remplace MG33BExx|6.72|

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
