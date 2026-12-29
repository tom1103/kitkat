# 11 Considérations relatives à l’installation électrique

## 11.1 Schéma de câblage

Ce chapitre donne un bref aperçu des connexions typiques d’un variateur. Se reporter à l’Illustration 79 pour un schéma de principe du variateur. Le variateur est conçu autour d’un module de puissance, d’une unité de commande et d’options d’E/S en option. La configuration exacte dépend du modèle de variateur.

**Illustration 79: Schéma de câblage des variateurs de fréquence avec carte de commande Ethernet**

## 11.2 Type de réseau et protection

### 11.2.1 Types de réseau

Le variateur peut fonctionner sur différents types de réseaux avec une tension d’alimentation nominale du réseau :

- TN-S, TN-C, TN-C-S, TT (triangle mis à la terre)

- IT (triangle non mis à la terre)

Pour plus d’informations sur les paramètres liés aux types de réseau, se reporter au guide d’application.

### 11.2.2 Courants sur le conducteur PE et courants d’égalisation/de fuite

Une configuration de mise à la terre de protection (PE) correctement dimensionnée est essentielle pour la sécurité du système de variateur protégeant contre les chocs électriques. Les connexions PE du variateur garantissent la sécurité du système, empêchant les courants de défaut uniques de générer des tensions dangereuses sur les pièces conductrices accessibles, telles que les pièces conductrices de la protection.

Le variateur doit être installé conformément aux exigences de raccordement PE et de liaison de protection supplémentaire spécifiées dans la norme EN 60364-5-54:2011 cl. 543 et 544. Pour la déconnexion automatique en cas de défaut côté moteur, il convient de s’assurer que l’impédance de la connexion PE entre le variateur et le moteur est suffisamment faible pour garantir la conformité à la norme CEI/ EN 60364-4-41:2017 cl. 411 ou 415. L’impédance doit être contrôlée par un test initial et périodique conformément à la norme CEI/EN 60364-4-41:2017.

Des exigences locales peuvent également s’appliquer.

La conception du système conformément à la norme CEI/EN 61800-5-1:2017 garantit l’adéquation au raccordement de PE et à la liaison de protection des pièces conductrices accessibles conformément à la norme EN 60364-5-54:2011. Lorsque le variateur est utilisé comme composant dans des applications spécifiques, des exigences spéciales pour la connexion correcte à la terre, par exemple celles spécifiées dans les normes EN 60204-1:2018 et CEI/EN 61439-1:2021, peuvent s’appliquer.

Dans les réseaux basse tension, des courants peuvent apparaître sur le conducteur de protection (PE), les conducteurs de liaison équipotentielle ainsi que les structures reliées au potentiel de terre comme effet indésirable. Étant donné qu’il existe différentes causes pour ces courants, il est intéressant de les connaître afin de les éviter.

Une configuration de variateur comprend une alimentation réseau, l’onduleur du variateur, son câblage et un moteur avec le côté charge. En raison du comportement des composants actifs et passifs et de la configuration électrique de l’installation, plusieurs phénomènes peuvent se produire et entraîner des courants sur le conducteur de protection.

- Le couplage inductif dû à l’asymétrie des câble d’alimentation réseau et/ou des barres bus peut provoquer un courant PE à la fréquence réseau et à ses harmoniques.

- L’accouplement inductif dû à l’asymétrie des câbles moteur peut provoquer un courant PE à la fréquence fondamentale du moteur.

- Dans le cadre du découplage capacitif du bus CC du filtre EMI avec PE, des courants PE peuvent se produire à 150 Hz/180 Hz.

- La distorsion de tension/le contenu harmonique sur le réseau peut généralement provoquer des courants PE dans la plage 150-2 000 Hz.

<span id="page-153"></span>

- Les courants en mode commun dus à la capacité du câble moteur des phases moteur à PE entraînent généralement des courants PE à la fréquence de commutation et des harmoniques généralement supérieurs à 2 kHz.

Le courant PE provient de plusieurs sources et dépend des différentes configurations système :

- Filtre RFI

- Longueur de câble moteur

- Blindage de câble moteur

- Alimentation du variateur

### 11.2.3 Mesure du courant PE

Étant donné que les courants ont des fréquences différentes, il n’est pas utile de mesurer uniquement une valeur efficace. Au lieu de cela, il est nécessaire d’effectuer une mesure de fréquence/FFT. Pour ce faire, utiliser un oscilloscope approprié ou un équipement de mesure spécifique. Le simple fait d’analyser la valeur effective à l’aide d’une pince de mesure de courant au niveau de la connexion PE du variateur entraîne des résultats insuffisants et trompeurs.

![](_img/p0153-10.png){width=682px}

**Illustration 80: Exemple de mesure FFT**

- **1** f < 50 Hz : Typique pour le couplage inductif dans des **2** f = 150-2 500 Hz : Composants harmoniques types dans le câbles et des conducteurs asymétriques. réseau.

   - f = 150 Hz : Courant en mode commun type dû au redresseur avec bus CC.

![](_img/p0153-14.png){width=362px}

- **3** f > 2 kHz : Courant en mode commun type dû au couplage capacitif entre le câble/moteur et la terre.

<span id="page-154"></span>

**AVERTISSEMENT**

##### RISQUE DE CHOC ÉLECTRIQUE – RISQUE DE COURANT DE FUITE

- Les courants de fuite dépassent 3,5 mA. Si le variateur n’est pas correctement raccordé à la protection par mise

à la terre (PE), cela peut entraîner des blessures graves, voire mortelles.

- Veiller à ce que le conducteur de protection par mise à la terre renforcée soit conforme à la norme CEI 60364-5-54 cl. 543.7 ou aux réglementations de sécurité locales pour les équipements à courant de contact élevé. La protection de mise à la terre renforcée du variateur peut être réalisée avec :

- un conducteur PE d’une section minimale de 10 mm<sup>2</sup> (8 AWG) Cu ou 16 mm<sup>2</sup> (6 AWG) Al.

- un conducteur PE supplémentaire de la même section que le conducteur PE d’origine spécifié par la norme CEI 60364-5-54, avec une section minimale de 2,5 mm<sup>2</sup> (14 AWG) (avec protection mécanique) ou 4 mm<sup>2</sup> (12 AWG) (sans protection mécanique).

- un conducteur PE entièrement enfermé dans une protection ou protégé sur toute sa longueur contre les dommages mécaniques.

- une partie de conducteur PE d’un câble de puissance multiconducteur avec une section de conducteur PE minimale de 2,5 mm<sup>2</sup> (14 AWG) (avec connexion à demeure ou enfichable au moyen d’un connecteur industriel. Le câble de puissance multiconducteur doit être installé avec un serre-câble approprié).

- REMARQUE : Dans la norme CEI/EN 60364-5-54 cl. 543.7 et certaines normes d’application (p. ex. CEI/ EN 60204-1), la limite pour l’exigence d’un conducteur de protection de mise à la terre renforcée est un courant de fuite de 10 mA.

**AVERTISSEMENT**

##### RISQUE DE COURANT DE FUITE

Les courants de fuite peuvent dépasser 5 %. Une mauvaise mise à la terre du variateur peut entraîner des blessures graves, voire mortelles.

- S’assurer que la taille minimale du conducteur de terre est conforme aux réglementations de sécurité locales relatives aux équipements à courant de contact élevé.

La mise à la terre de protection (PE) et la liaison équipotentielle sont généralement reliées entre elles de sorte que les courants de liaison équipotentielle sont également répartis sur l’ensemble du système PE.

Les courants PE et leur impact sur le système peuvent être évités ou réduits en utilisant des câbles de moteur courts, des câbles symétriques (en particulier pour les courants nominaux > 50 A) ou des câbles blindés avec une faible capacité entre les conducteurs et PE.

### 11.2.4 Protection du relais de protection différentielle (RCD)

Les relais de protection différentielle (RCD) peuvent être utilisés pour fournir une protection supplémentaire contre les risques d’électrocution et d’incendie dus aux courants de défaut dus à des défauts d’isolation ou à des courants de fuite élevés. Des considérations supplémentaires sont nécessaires lorsque des RCD sont utilisés devant le variateur. Les RCD doivent toujours être installés conformément aux réglementations locales.

<span id="page-155"></span>

**AVERTISSEMENT**

##### RISQUE D’ÉLECTROCUTION ET D’INCENDIE – CONFORMITÉ RCD

Si un relais de protection différentielle (RCD) de type B n’est pas utilisé, il se peut que le RCD ne fournisse pas la protection prévue, ce qui peut entraîner la mort, des incendies ou d’autres dangers graves.

l Lorsqu’un RCD est utilisé comme protection contre l’électrocution ou l’incendie, seul un dispositif de type B est autorisé du côté alimentation.

Les dispositifs RCD/RCM ne peuvent pas faire la différence entre les courants de fonctionnement et de défaut et leur fonction peut être altérée. Les RCD peuvent être déclenchés même s’il n’y a pas de défaut d’isolation dans l’installation.

Le courant mesuré par un RCD/RCM sur les phases réseau peut différer du courant PE mesuré. Ceci est dû au fait que le courant PE magnétique couplé n’est pas présent sur les phases réseau.

Les caractéristiques de fréquence des RCD de type B ne sont pas complètement normalisées et des écarts spécifiques au fournisseur doivent être attendus dans la plage de fréquences supérieure. Pour plus d’informations, se reporter à la documentation du RCD concerné.

### 11.2.5 Dispositifs de contrôle de l’isolation

En cas d’exploitation sur un réseau IT, des dispositifs de contrôle de l’isolation peuvent être utilisés pour observer l’intégrité de l’isolation dans le câblage d’alimentation, le moteur, le câblage moteur et le variateur.

Applications typiques :

- Détection préventive de la dégradation du système d’isolation.

- Détection de défaut de terre sur le réseau IT.

Le contrôleur d’isolation est un composant clé sur une installation réseau IT. Il permet une maintenance préventive et avertit en cas de défaut de terre. Il existe plusieurs types de contrôleurs d’isolation avec différents principes de fonctionnement, par exemple l’injection de tension CC, l’injection de tension CC avec polarité alternée et l’injection de courant. Tous les contrôleurs d’isolation ne sont pas compatibles avec les systèmes de variateur en raison des capacités à la terre et des variateurs produisant des tensions en mode commun. Il est essentiel que le contrôleur d’isolation utilisé dans une installation de variateur soit compatible avec les variateurs.

## 11.3 Directives d’installation conforme aux critères CEM

### 11.3.1 Directives d’installation conforme aux critères CEM

Ce chapitre présente de manière générale les bonnes pratiques d’installation conforme aux critères CEM. Pour obtenir une installation conforme aux critères CEM, suivre les instructions fournies dans les guides d’installation et de sécurité fournis avec le variateur.

<span id="page-156"></span>

**REMARQUE**

Selon la directive CEM, un système est défini comme une combinaison de plusieurs types d’équipements, de produits finis et/ ou de composants combinés, conçus et/ou assemblés par la même personne (fabricant du système) et destinés à être mis sur le marché en tant qu’unité fonctionnelle unique pour un utilisateur final et destinés à être installés et utilisés ensemble pour effectuer une tâche spécifique.

La directive CEM s’applique aux produits/systèmes et aux installations, mais si l’installation est constituée de produits/systèmes marqués CE, elle peut également être considérée comme conforme à la directive CEM. Les installations ne portent pas le marquage CE.

Conformément à la directive CEM, , en tant que constructeur de produits/systèmes, est responsable de l’obtention des exigences essentielles de la directive CEM et de l’apposition du marquage CE. Pour les systèmes utilisant la répartition de la charge et d’autres bornes CC, ne peut garantir la conformité à la directive CEM que lorsque des combinaisons de produits sont raccordées comme décrit dans la documentation technique.

Si des produits tiers sont connectés à la répartition de la charge ou à d’autres bornes CC sur les variateurs de fréquence, ne peut pas garantir que les exigences CEM sont respectées.

S’il est installé dans des environnements résidentiels et non conforme à la catégorie C1, le variateur peut ne pas fournir une protection adéquate à la réception radio dans ces endroits. Dans ces cas-là, des mesures d’atténuation supplémentaires peuvent être nécessaires, par exemple l’utilisation d’un blindage ou l’augmentation de la distance entre les produits concernés.

Si le variateur n’est pas conforme à la catégorie C1 ou C2, il ne doit pas être installé dans un réseau public basse tension alimentant des locaux résidentiels. Des interférences radioélectriques peuvent se produire lors d’une utilisation sur ce type de réseau. Suivre les instructions d’installation fournies dans le guide d’installation spécifique au produit.

Si les filtres RFI du variateur sont désactivés, le variateur satisfait à la catégorie C4. Dans ce cas, le variateur est destiné à être utilisé dans une installation alimentée par une alimentation qui ne rayonne pas, par exemple un transformateur ou un générateur dédié, ou des lignes souterraines basse tension. Si les instructions d’installation ne sont pas suivies attentivement, des interférences radioélectriques peuvent se produire.

Se reporter à l’Illustration 81 pour un exemple sur la façon de garantir une installation conforme aux critères CEM.

<span id="page-157"></span>

![](_img/p0157-01.png){width=644px}

**Illustration 81: Exemple d’installation conforme aux exigences CEM**

- **1** Contrôleur logique programmable (PLC)

- **3** Câbles de commande

- **5** Options d’alimentation réseau, voir CEI/EN 61800-5-1

- **7** Rondelles éventail

- **9** Câble moteur (blindé)

- **11** Contacteur de sortie

- **2** Câble d’égalisation de 16 mm<sup>2</sup> (6 AWG) minimum

   - Au moins 200 mm (7,9 po) entre les câbles de commande, moteur et d’alimentation réseau

- **4**

- **6** Surface nue (non peinte)

- **8** Câble du frein (blindé) – non illustré, mais le même principe de mise à la terre que pour le câble moteur s’applique

- **10** Câble d’alimentation réseau (non blindé)

- **12** Isolation de câble dénudée

<span id="page-158"></span>

- **13** Barre bus de mise à la terre commune. Respecter les **14** Résistance de freinage réglementations nationales et locales relatives à la mise à la terre d’armoire.

|**15**|Bornier|**16**|Raccordement au moteur|
|---|---|---|---|
|**17**|Moteur|**18**|Presse-étoupe CEM|

### 11.3.2 Câbles de puissance et mise à la terre

En fonction du montage et du niveau de conformité CEM requis, l’utilisation de câbles blindés est nécessaire pour les connexions du moteur, du frein et CC. Il est également possible d’utiliser des câbles non blindés dans un conduit métallique.

En cas d’utilisation d’un câble blindé, il est important de raccorder l’écran via une connexion à 360°. Raccorder l’écran à l’aide des brides fournies et éviter les queues de cochon, car elles limitent la fonctionnalité de blindage.

![](_img/p0158-06.png){width=683px}

**Illustration 82: Installation du blindage de câble**

**REMARQUE**

##### CÂBLES BLINDÉS

Si aucun câble blindé ou conduit métallique n’est utilisé, l’unité et l’installation ne sont pas conformes aux limites réglementaires.

Si un câble non blindé est utilisé pour raccorder une résistance de freinage, il est recommandé de tordre les câbles pour réduire le bruit électrique.

S’assurer que les câbles sont aussi courts que possible, afin de réduire le niveau d’interférences de l’ensemble du système et de limiter au maximum les pertes.

<span id="page-159"></span>

**AVERTISSEMENT**

##### RISQUE DE CHOC ÉLECTRIQUE – RISQUE DE COURANT DE FUITE

Les courants de fuite dépassent 3,5 mA. Si le variateur n’est pas correctement raccordé à la protection par mise à la terre (PE), cela peut entraîner des blessures graves, voire mortelles.

- Veiller à ce que le conducteur de protection par mise à la terre renforcée soit conforme à la norme CEI 60364-5-54 cl. 543.7 ou aux réglementations de sécurité locales pour les équipements à courant de contact élevé. La protection de mise à la terre renforcée du variateur peut être réalisée avec :

- un conducteur PE d’une section minimale de 10 mm<sup>2</sup> (8 AWG) Cu ou 16 mm<sup>2</sup> (6 AWG) Al.

- un conducteur PE supplémentaire de la même section que le conducteur PE d’origine spécifié par la norme CEI 60364-5-54, avec une section minimale de 2,5 mm<sup>2</sup> (14 AWG) (avec protection mécanique) ou 4 mm<sup>2</sup> (12 AWG) (sans protection mécanique).

- un conducteur PE entièrement enfermé dans une protection ou protégé sur toute sa longueur contre les dommages mécaniques.

- une partie de conducteur PE d’un câble de puissance multiconducteur avec une section de conducteur PE minimale de 2,5 mm<sup>2</sup> (14 AWG) (avec connexion à demeure ou enfichable au moyen d’un connecteur industriel. Le câble de puissance multiconducteur doit être installé avec un serre-câble approprié).

- REMARQUE : Dans la norme CEI/EN 60364-5-54 cl. 543.7 et certaines normes d’application (p. ex. CEI/ EN 60204-1), la limite pour l’exigence d’un conducteur de protection de mise à la terre renforcée est un courant de fuite de 10 mA.

Mettre le variateur à la terre conformément aux normes et directives en vigueur. Utiliser un fil de terre séparé pour la puissance d’entrée, la puissance du moteur et le câblage de commande. Terminer chaque fil de terre séparément, en respectant les exigences de dimension.

Respecter les exigences de câblage du fabricant du moteur lors du raccordement aux moteurs.

Raccourcir au maximum le câble de mise à la terre. La section de câble minimale pour les fils de terre est 10 mm<sup>2</sup> (7 AWG). Il est également possible d’utiliser 2 fils de terre avec terminaison séparée. Ne pas mettre à la terre plusieurs variateurs de fréquence en guirlande (voir l’Illustration 83).

<span id="page-160"></span>

![](_img/p0160-01.png){width=296px}

PE

**Illustration 83: Principe de mise à la terre**

### 11.3.3 Câbles de commande

Utiliser des câbles blindés pour le câblage de commande et éviter de placer les fils de commande à côté des câbles de puissance. Idéalement, isoler les câbles de commande des câbles de puissance (alimentation réseau, moteur, frein et CC) en les acheminant séparément ou en maintenant une distance minimale de 200 mm (7,9 po). Pour le blindage optionnel, les deux extrémités des câbles de commande blindés doivent avoir le blindage connecté.

Maintenir les câbles de signal 24 V à l’écart des signaux 110 V ou 230 V des relais, par exemple.

Si le variateur est raccordé à une thermistance, s’assurer que le câblage est blindé et renforcé/doublement isolé. Une tension d’alimentation de 24 V CC est recommandée.

À des fins de communication et pour les lignes de commande/contrôle, suivre la norme de protocole particulière.

## 11.4 Considérations relatives à l’installation du moteur

### 11.4.1 Vue d’ensemble

Pour choisir un variateur de fréquence, tenir compte des aspects suivants :

- **Limites de couple** : Lorsqu’un variateur de fréquence commande un moteur, les limites de couple peuvent être définies pour ce moteur. La sélection d’un variateur de fréquence avec un dimensionnement puissance apparent correspondant au courant ou à la puissance nominale du moteur garantit que la charge requise sera entraînée en toute fiabilité. Il faut néanmoins garder une réserve supplémentaire pour garantir une accélération sans à-coups de la charge et pour gérer les pics de charge occasionnels.

- **Courants nominaux** du variateur et du moteur. Le dimensionnement puissance n’est qu’une indication approximative.

- Corriger la **tension de fonctionnement** .

- S’assurer que le moteur résiste au **pic de tension maximal** sur les bornes du moteur.

- **Plage de vitesse requise** : Un fonctionnement au-dessus de la fréquence nominale d’alimentation du moteur (50 Hz ou 60 Hz) n’est possible qu’à puissance réduite. Un fonctionnement à basse fréquence et à couple élevé peut entraîner une surchauffe du moteur en raison d’un refroidissement insuffisant.

<span id="page-161"></span>

- **Déclassement** : Les moteurs synchrones nécessitent un déclassement, généralement 2 à 3 fois, car le facteur de puissance et donc le courant peuvent être élevés à basse fréquence.

- **Performance de surcharge** : Le variateur limite rapidement le courant à 160 % ou 200 % du courant total. Un moteur standard à vitesse fixe tolère ces surcharges.

- **Arrêt du moteur** : S’il est nécessaire d’arrêter le moteur rapidement, l’utilisation d’une résistance de freinage doit être envisagée (sélectionner les bornes de freinage sur l’iC7-Automation) pour absorber l’énergie.

- Le **sens de rotation** lors du raccordement aux bornes de sortie du variateur de fréquence U-V-W est conforme aux spécifications des normes NEMA MG1 et CEI 60034-8. S’assurer que le sens de rotation est correct dans l’application finale afin d’éviter toute situation potentiellement dangereuse. Si un seul sens de rotation est requis, il est recommandé de paramétrer le variateur pour qu’il fonctionne uniquement dans le sens approprié.

![](_img/p0161-05.png){width=119px}

**AVERTISSEMENT**

##### TENSION INDUITE

La tension induite des câbles moteur de sortie acheminés ensemble ou à proximité d'autres câbles d'alimentation peut charger les condensateurs de l’équipement, même lorsque la puissance réseau est hors tension et verrouillée. Le fait de ne pas acheminer les câbles moteur de sortie séparément ou de ne pas utiliser de câbles blindés peut entraîner des blessures graves, voire mortelles.

l Installer les câbles moteur de sortie dans des conduits séparés ou utiliser des câbles blindés.

Pour les principes de base de la protection de l’isolation du moteur et des paliers dans les systèmes de variateur de fréquence, voir <u>11.4.3 Isolation du moteur et 11.4.5 Courants de palier.</u>

### 11.4.2 Types de moteurs pris en charge

Les variateurs iC7-Automation sont compatibles avec :

- Moteurs asynchrones à induction CA

- Moteurs synchrones à magnétisation permanente

Les variateurs sont indépendants du moteur et peuvent être connectés à n’importe quelle marque de moteur. Pour savoir comment configurer les moteurs, se reporter au guide d’application pertinent.

Pour plus d’informations sur les types de moteur pris en charge, contacter Danfoss.

### 11.4.3 Isolation du moteur

En raison de la rapidité de commutation et des réflexions dans les câbles, les moteurs sont soumis à des contraintes de tension plus importantes dans les enroulements lorsqu’ils sont alimentés par des variateurs de fréquence plutôt que par une tension d’alimentation sinusoïdale.

Quelle que soit la fréquence, la sortie du variateur de fréquence est composée d’impulsions approximativement de la tension du bus CC du variateur avec un temps de montée court. La tension d’impulsion peut presque doubler aux bornes du moteur, en fonction des caractéristiques d’atténuation et de réflexion du câble moteur et des bornes. Cela sollicite l’isolation de l’enroulement du moteur et peut entraîner sa rupture, ce qui peut provoquer des étincelles.

En fonction de la tension et de la longueur du câble, un filtre ou une isolation renforcée du moteur est nécessaire.

**Tableau 70: Protection recommandée pour l’enroulement du moteur**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Tension (V)</strong></th><th><strong>Longueur de câble (m [pi])</strong></th><th><strong>Protection</strong></th></tr>
<tr><td>500-600</td><td>&lt;150 (492)</td><td>Isolation et filtre dU/dt</td></tr>
<tr><td>&gt;600</td><td>&lt;150 (492)</td><td>Isolation et filtre dU/dt</td></tr>
<tr><td>&gt;600</td><td>&gt;150 (492)</td><td>Isolation</td></tr>
</table>
</div>

<span id="page-162"></span>

### 11.4.4 Moteurs parallèles

De nombreuses applications utilisent plusieurs moteurs fonctionnant à la même vitesse. Dans certains cas, un variateur commande plusieurs moteurs. En cas de commande de plusieurs moteurs, les conditions suivantes doivent être remplies :

- Tous les moteurs doivent fonctionner à la même vitesse.

- La conception doit intégrer le variateur comme point de panne unique.

- Tous les moteurs doivent être démarrés simultanément par le variateur. Si un moteur supplémentaire est raccordé pendant le fonctionnement des moteurs, il peut être nécessaire de surdimensionner le variateur pour éviter les défauts de surcourant.

### 11.4.5 Courants de palier

Les variateurs de fréquence peuvent provoquer des tensions en mode commun qui induisent des tensions entre les paliers du moteur, entraînant un flux de courant à travers ceux-ci. Pour protéger contre les courants de palier, utiliser des filtres sinus, des filtres mode commun ou une combinaison des deux.

Les courants de palier présentent deux types de comportement :

- Comportement de palier capacitif

- Comportement de palier résistif

La fréquence de commutation rapide de la tension de sortie du variateur de fréquence associée à la tension inhérente au mode commun produite par le variateur de fréquence entraîne une tension dans l’arbre. Les asymétries du moteur ou l’utilisation de câbles moteur asymétriques, en particulier dans les applications haute puissance où le courant du moteur dépasse 100-200 A, peuvent également entraîner une tension dans l’arbre.

Il est impossible de mesurer directement les courants de palier. Seule la connexion terre-rotor peut être mesurée dans une certaine mesure. À des tailles de moteur supérieures ou égales à 100 kW, on peut partir du principe que 10 à 30 % du courant en mode commun mesuré correspond à des courants de palier.

Le type de courant de palier résulte de tous les éléments dans l’installation, par exemple le câble moteur, le variateur, le type et la topologie du moteur, la charge sur l’arbre et l’installation mécanique, ainsi que la mise à la terre du système. Le meilleur moyen de commander les courants de palier est de combiner un filtrage en mode commun avec un filtre sinus ou d’utiliser un filtre tout mode qui réduit considérablement les courants de palier.

### 11.4.6 Protection thermique du moteur

Pendant le fonctionnement, le moteur raccordé au variateur peut être contrôlé pour éviter toute surchauffe.

**REMARQUE**

##### CHALEUR EXCESSIVE ET DÉGÂTS MATÉRIELS

Une surintensité peut produire une chaleur excessive dans le variateur. Si une protection contre les surintensités n’est pas prévue, cela peut entraîner un risque d’incendie et des dégâts matériels.

- Des dispositifs de protection supplémentaires, tels qu’une protection thermique du moteur ou une protection contre les courts-circuits entre le variateur de fréquence et le moteur, sont requis pour les applications multi-moteurs.

- Des fusibles d’entrée sont nécessaires pour assurer une protection contre les courts-circuits et les surcourants. S’ils ne sont pas installés en usine, les fusibles doivent être fournis par l’installateur. Se reporter à la documentation spécifique au produit pour les spécifications des fusibles.

En fonction de la criticité de la surchauffe, différentes modalités de surveillance peuvent être utilisées :

- Surveillance thermique électronique intégrée du moteur

- Capteurs externes connectés (capteurs Pt, Ni, PTC ou KTY)

<span id="page-163"></span>

Pour des informations sur la configuration des fonctionnalités, se reporter au guide d’application.

### 11.4.7 Fonction de relais thermique électronique

La fonction de relais thermique électronique (ETRETR) protège le moteur contre la surcharge thermique sans raccorder de dispositif externe en estimant la température du moteur en fonction de la charge actuelle et du temps.

La fonction ETR répond aux exigences pertinentes de la norme UL 61800-5-1, y compris l’exigence de conservation de la mémoire thermique, et garantit un niveau de protection de classe 20.

**REMARQUE**

##### DÉGÂTS MATÉRIELS

Le réglage par défaut ne prévoit pas de protection contre la surcharge du moteur. La fonction ETR assure une protection du moteur contre la surcharge de classe 20. En l’absence de réglage de la fonction ETR, la protection du moteur contre la surcharge n’est pas assurée et des dommages matériels peuvent survenir en cas de surchauffe du moteur.

l Activer la fonction ETR. Voir le guide d’application pour plus d’informations.

### 11.4.8 Capteurs externes connectés

La surveillance peut être effectuée à l’aide d’une entrée analogique ou d’entrées digitales sur la carte d’E/S ou avec des options d’extension fonctionnelle. Les capteurs doivent être à double isolation ou avoir une isolation renforcée entre le moteur et la commande du variateur.

L’entrée analogique permet de mesurer la température à l’aide de capteurs externes.

L’utilisation d’une entrée digitale permet de surveiller avec un capteur PTC. Le PTC doit être connecté à 24 V CC à l’entrée digitale.

## 11.5 Considérations relatives aux câbles de puissance

### 11.5.1 Vue d’ensemble

Lors de la sélection des câbles de puissance, tenir compte des éléments suivants :

- L’ensemble du câblage doit être conforme aux réglementations nationales et locales en matière de sections de câble et de température ambiante.

- Les variateurs sont conçus pour être utilisés avec des câbles en cuivre nominaux à 70 °C (158 °F) pour les châssis jusqu’à Fx07. Pour Fx08-Fx12, un câble en cuivre nominal à 90 °C (194 °F) est recommandé. Sauf indication contraire, la température ambiante du variateur correspond à la valeur nominale du câble.

- Des câbles en aluminium peuvent être utilisés à partir de 35 mm<sup>2</sup> . Les connexions correctes doivent être sécurisées en retirant la couche d’oxyde et en appliquant un composé de joint.

- Des cosses de câble sont nécessaires pour le fil PE des châssis FA02-FA05.

Pour plus de détails sur le dimensionnement du connecteur d’alimentation, voir <u>8.5 Connecteurs d’alimentation. Les dimensions</u> s’appliquent aux câbles pleins et toronnés.

### 11.5.2 Exigences de couple

Les raccordements doivent être serrés au couple correct. Voir le <u>Tableau 71, le Tableau 72, et le Tableau 73.</u>

**Tableau 71: Exigences de couple pour les châssis IP20/UL type ouvert**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Châssis</strong></th><th><strong>Réseau/moteur [Nm (po-lb)]</strong></th><th><strong>CC/frein [Nm (po-lb)]</strong></th><th><strong>Mise à la terre [Nm (po-lb)]</strong></th></tr>
<tr><td>FA02</td><td>0,7 (6,2)</td><td>0,7 (6,2)</td><td>2-3 (17,7-26,5)</td></tr>
<tr><td>FA03</td><td>0,7 (6,2)</td><td>0,7 (6,2)</td><td>2-3 (17,7-26,5)</td></tr>
</table>
</div>

<span id="page-164"></span>

**Tableau 71: Exigences de couple pour les châssis IP20/UL type ouvert - (suite)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Châssis</strong></th><th><strong>Réseau/moteur [Nm (po-lb)]</strong></th><th><strong>CC/frein [Nm (po-lb)]</strong></th><th><strong>Mise à la terre [Nm (po-lb)]</strong></th></tr>
<tr><td>FA04</td><td>1,2-1,5 (10,6-13,3)</td><td>1,2-1,5 (10,6-13,3)</td><td>2-3 (17,7-26,5)</td></tr>
<tr><td>FA05</td><td>2,0-2,5 (17,7-22,1)</td><td>2,0-2,5 (17,7-22,1)</td><td>2-3 (17,7-26,5)</td></tr>
<tr><td>FA06</td><td>14 (124)</td><td>14 (124)</td><td>2-3 (17,7-26,5)</td></tr>
<tr><td>FA07</td><td>14 (124)</td><td>14 (124)</td><td>2-3 (17,7-26,5)</td></tr>
<tr><td>FA08</td><td>20 (177)</td><td>14 (124)</td><td>2-3 (17,7-26,5)</td></tr>
<tr><td>FA09</td><td>19 (168)</td><td>19 (168)</td><td>9,6 (84)</td></tr>
<tr><td>FA10</td><td>19 (168)</td><td>19 (168)</td><td>19 (168)</td></tr>
<tr><td>FA11</td><td>19 (168)/35 (310)</td><td>19 (168)</td><td>9,6 (84)/19 (168)</td></tr>
<tr><td>FA12</td><td>19 (168)/35 (310)</td><td>19 (168)</td><td>9,6 (84)/19 (168)</td></tr>
</table>
</div>

**Tableau 72: Exigences de couple pour les châssis IP21/UL type 1**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Châssis</strong></th><th><strong>Réseau/moteur [Nm (po-lb)]</strong></th><th><strong>CC/frein [Nm (po-lb)]</strong></th><th><strong>Mise à la terre [Nm (po-lb)]</strong></th></tr>
<tr><td>FK06</td><td>14 (124)</td><td>14 (124)</td><td>2-3 (17,7-26,5)</td></tr>
<tr><td>FK07</td><td>14 (124)</td><td>14 (124)</td><td>2-3 (17,7-26,5)</td></tr>
<tr><td>FK08</td><td>20 (177)</td><td>14 (124)</td><td>2-3 (17,7-26,5)</td></tr>
<tr><td>FK09<sup>(1)</sup></td><td>19 (168)</td><td>19 (168)</td><td>9,6 (84)</td></tr>
<tr><td>FK10<sup>(2)</sup></td><td>19 (168)</td><td>19 (168)</td><td>9,6 (84)</td></tr>
<tr><td>FK11</td><td>19 (168)/35 (310)</td><td>19 (168)</td><td>19 (168)</td></tr>
<tr><td>FK12</td><td>19 (168)/35 (310)</td><td>19 (168)</td><td>19 (168)</td></tr>
</table>
</div>

_1) S’applique aux modèles FK09a et FK09c._

_2) S’applique aux modèles FK10a et FK10c._

**Tableau 73: Exigences de couple pour les châssis IP54/IP55/UL type 12**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Châssis</strong></th><th><strong>Réseau/moteur [Nm (po-lb)]</strong></th><th><strong>CC/frein [Nm (po-lb)]</strong></th><th><strong>Mise à la terre [Nm (po-lb)]</strong></th></tr>
<tr><td>FB09</td><td>19 (168)</td><td>19 (168)</td><td>9,6 (84)</td></tr>
<tr><td>FB10</td><td>19 (168)</td><td>19 (168)</td><td>9,6 (84)</td></tr>
<tr><td>FB11</td><td>19 (168)/35 (310)</td><td>19 (168)</td><td>19 (168)</td></tr>
<tr><td>FB12</td><td>19 (168)/35 (310)</td><td>19 (168)</td><td>19 (168)</td></tr>
</table>
</div>

## 11.6 Connexions des câbles de commande

### 11.6.1 Vue d’ensemble

Des exemples sont présentés avec la carte de commande et la carte d’E/S de base en option. Les configurations d’E/S standard sont décrites avec des références aux fonctionnalités et à la numérotation des connecteurs. Pour plus d’informations sur les performances des E/S, voir le chapitre _Données techniques générales_ . Pour plus d’informations sur l’adressage des E/S, se reporter au guide d’application correspondant.

La configuration standard correspond à la logique 24 V (logique NPN). Le fonctionnement en logique inverse est défini dans le logiciel. Pour connaître l’emplacement de toutes les connexions E/S de la carte de commande avec la carte d’E/S de base en option, voir l’Illustration 84.

<span id="page-165"></span>

Les raccordements de commande dans les variateurs iC7-Automation sont disponibles en trois couleurs différentes, chacune indiquant une caractéristique différente du connecteur.

**Tableau 74: Couleurs des connecteurs de commande**

|**Couleur**|**Fonctionnalité**|
|---|---|
|Gris|Commande basse tension (jusqu’à 24 V)|
|Noir|Commande d’E/S isolée pouvant prendre en charge jusqu’à 250 V CA|
|Jaune|Sécurité fonctionnelle|
|X1|e30bi689.10<br>X2|

![](_img/p0165-04.png){width=313px}

**Illustration 84: Emplacement des connexions sur la carte de commande sans option d’extension fonctionnelle**

<span id="page-166"></span>

**Tableau 75: Connecteurs E/S**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Emplacement</strong></th><th><strong>Nom de connecteur</strong></th><th><strong>Fonction</strong></th><th><strong>Couleur</strong></th></tr>
<tr><td rowspan="3">Carte de commande</td><td>X31</td><td>Connecteur de sécurité fonctionnelle</td><td>Jaune</td></tr>
<tr><td>X32</td><td>Connecteur de sécurité fonctionnelle</td><td>Jaune</td></tr>
<tr><td>X61</td><td>Alimentation externe 24 V</td><td>Gris</td></tr>
<tr><td rowspan="4">E/S de base (+BDBA)</td><td>X11</td><td>Connecteur E/S digitale</td><td>Gris</td></tr>
<tr><td>X12</td><td>Connecteur E/S analogique</td><td>Gris</td></tr>
<tr><td>X101</td><td>Relais 1</td><td>Noir</td></tr>
<tr><td>X102</td><td>Relais 2</td><td>Noir</td></tr>
</table>
</div>

Les variateurs de fréquence peuvent être équipés d’une à quatre options d’extension fonctionnelle. Le nombre d’options dépend du châssis. Pour plus d’informations sur le nombre d’emplacements d’option dans chaque châssis, voir 7.3.1 <u>Vue d’ensemble.</u>

### 11.6.2 E/S de sécurité fonctionnelle (X31, X32)

Les E/S de sécurité fonctionnelle sont configurées par défaut pour le retour STO et STO double canal. Pour garantir une installation correcte, l’E/S dispose de 2 connecteurs qui ne sont pas interchangeables.

Si des fonctions de sécurité fonctionnelle autres que **STO, non évolutif (+BEF1)** ont été sélectionnées dans la configuration du variateur, les E/S peuvent être reconfigurées. Utiliser 24 V et GND des connecteurs X31/X32 lors de l’utilisation des E/S de sécurité fonctionnelle.

**REMARQUE**

Si **STO, non évolutif** (+BEF1) a été sélectionné, la carte de commande ne prend en charge que la STO câblée et ne peut pas être reconfigurée.

**Tableau 76: Fonctions d’E/S de sécurité fonctionnelle**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="3"><strong>X31</strong></th><th colspan="3"><strong>X32</strong></th></tr>
<tr><td><strong>Borne</strong></td><td><strong>Nom de la borne</strong></td><td><strong>Fonction</strong></td><td><strong>Borne</strong></td><td><strong>Nom de la borne</strong></td><td><strong>Fonction</strong></td></tr>
<tr><td>41</td><td>24 V</td><td>+ Sortie 24 V CC</td><td>45</td><td>GND</td><td>0 V/GND</td></tr>
<tr><td>42</td><td>S.INA+</td><td>+ Entrée de sécurité canal A</td><td>46</td><td>S.INA-</td><td>– Entrée de sécurité canal A</td></tr>
<tr><td>43</td><td>S.INB+</td><td>+ Entrée de sécurité canal B</td><td>47</td><td>S.INB-</td><td>– Entrée de sécurité canal B</td></tr>
<tr><td>44</td><td>S.FB+</td><td>+ Retour STO</td><td>48</td><td>S.FB-</td><td>– Retour STO</td></tr>
</table>
</div>

### 11.6.3 Alimentation externe 24 V (X61)

Le variateur offre la possibilité de connecter une alimentation externe 24 V CC à la carte de commande. Si l’alimentation réseau est coupée, l’alimentation externe 24 V permet un fonctionnement continu de la communication par bus, des programmes de commande intégrés et de la commande des E/S.

**Tableau 77: Externe 24 V (X61)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Borne</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>61</td><td>Alimentation externe +24 V</td></tr>
<tr><td>62</td><td>GND</td></tr>
</table>
</div>

<span id="page-167"></span>

### 11.6.4 E/S digitales et analogiques (X11/X12)

Des E/S digitales et analogiques supplémentaires sont disponibles sur la carte d’E/S de base en option. Voir le Tableau 78 et le Tableau <u>79 pour la configuration et les fonctions prises en charge de chaque E/S. Pour plus d’informations sur les fonctionnalités, se reporter au</u> guide d’application correspondant.

Le connecteur X11 couvre les E/S digitales, les E/S impulsions et un dispositif de prise en charge du codeur (HTL). Le réglage standard est Logique NPN (24 V), mais il peut être modifié par un paramètre et réglé sur PNP (logique négative). Pour les autres variantes de codeur, une option Encoder/Resolver est nécessaire.

Le connecteur X12 prend en charge les E/S analogiques et les capteurs de température.

**Tableau 78: Connecteur E/S X11 : E/S impulsions et digitale**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de borne</strong></th><th><strong>Nom de la borne</strong> <sup>(1)</sup></th><th><strong>Fonction</strong></th></tr>
<tr><td>11</td><td>–</td><td>+24 V</td></tr>
<tr><td>12</td><td>–</td><td>+24 V</td></tr>
<tr><td>13</td><td>T13</td><td>Entrée digitale 1</td></tr>
<tr><td>14</td><td>T14</td><td>Entrée digitale 2</td></tr>
<tr><td>15</td><td>T15</td><td>Entrée digitale/Sortie digitale 1</td></tr>
<tr><td>16</td><td>T16</td><td>Entrée digitale/Sortie digitale 2 (prend également en charge une sortie impulsions ou une entrée impulsions)</td></tr>
<tr><td>17</td><td>T17</td><td>Entrée digitale 3 (prend également en charge l’entrée codeur A)</td></tr>
<tr><td>18</td><td>T18</td><td>Entrée digitale 4 (prend également en charge l’entrée codeur B)</td></tr>
<tr><td>19</td><td>–</td><td>GND</td></tr>
<tr><td>20</td><td>–</td><td>GND</td></tr>
</table>
</div>

_1) Le nom de la borne est utilisée dans l’application logicielle pour identifier la borne._

**Tableau 79: Connecteur E/S X12 : E/S analogiques**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de borne</strong></th><th><strong>Nom de la borne</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>31</td><td>T31</td><td>Sortie analogique (0-10 V, 0/4-20 mA)</td></tr>
<tr><td>32</td><td>–</td><td>Référence +10 V</td></tr>
<tr><td>33</td><td>T33</td><td>Entrée analogique 1 (±10 V, 0/4-20 mA)</td></tr>
<tr><td>34</td><td>T34</td><td>Entrée analogique 2 (±10 V, 0/4-20 mA)</td></tr>
<tr><td>35</td><td>–</td><td>GND</td></tr>
</table>
</div>

**ATTENTION**

##### ISOLATION THERMISTANCE

Risque de blessures ou d’endommagement de l’équipement.

l Pour répondre aux exigences d’isolation PELV, utiliser uniquement des thermistances à isolation renforcée ou double.

### 11.6.5 Relais (X101/X102)

La carte d’E/S de base comporte deux relais. Chaque relais est isolé galvaniquement des autres commandes et peut fonctionner à des tensions allant jusqu’à 250 V. Les conditions d’installation pertinentes doivent être respectées.

<span id="page-168"></span>

![](_img/p0168-01.png){width=683px}

**Illustration 85: Fonctionnalité des relais X101 et X102**

**Tableau 80: Fonctions des connecteurs X101 et X102**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Borne X101</strong><br><strong>(Nom de la borne : T2)</strong><sup>(1) (1)</sup></th><th colspan="2"><strong>Borne X102</strong><br><strong>(Nom de la borne : T5)</strong><sup>(1)</sup></th></tr>
<tr><td><strong>Numérotation</strong></td><td><strong>Fonction</strong></td><td><strong>Numéro</strong></td><td><strong>Fonction</strong></td></tr>
<tr><td>1</td><td>Commun</td><td>4</td><td>Commun</td></tr>
<tr><td>2</td><td>Normalement ouvert (NO)</td><td>5</td><td>Normalement ouvert (NO)</td></tr>
<tr><td>3</td><td>Normalement fermé (NF)</td><td>6</td><td>Normalement fermé (NF)</td></tr>
</table>
</div>

_1) Le nom de la borne est utilisée dans l’application logicielle pour identifier la borne._

### 11.6.6 Ports de communication (X0, X1, X2)

#### 11.6.6.1 Vue d’ensemble

L’emplacement des ports de communication dépend du châssis. Toutes les connexions se trouvent sur la carte de commande, mais le câblage diffère selon les châssis.

#### 11.6.6.2 Emplacements des ports de communication dans les châssis FA02-FA12

Le port X0 se trouve sur la carte de commande, comme indiqué sur l’Illustration 86. Le port est généralement utilisé pour se connecter à un PC ou à un équipement similaire pour configurer le variateur.

![](_img/p0168-11.png){width=214px}

![](_img/p0168-12.png){width=9px}

**Illustration 86: Emplacement du port X0 sur la carte de commande**

Les interfaces de communication X1 et X2 se trouvent sur le dessus du variateur de fréquence, comme indiqué sur l’Illustration 87. Des connecteurs RJ45 de qualité industrielle sont recommandés pour une connexion optimale.

Une plaque de fixation/écran combinée, la plaque CEM du bus de terrain, est disponible en tant qu’accessoire pour renforcer la fixation mécanique des câbles. Pour plus de détails sur la commande, voir <u>12.5 Commande de pièces self-service.</u>

<span id="page-169"></span>

![](_img/p0169-01.png){width=682px}

**Illustration 87: Emplacement de l’interface de communication, X1/X2 dans les châssis FA02-FA12 (avec la plaque CEM en option)**

#### 11.6.6.3 Emplacements des ports de communication dans les châssis FB09-FB12/FK06-FK12

Le port X0 se trouve sur la carte de commande et les ports de communication X1 et X2 sont situés à l’intérieur du variateur de fréquence.

La position des ports et le chemin de câblage recommandé sont indiqués sur l’Illustration 88 et l’Illustration 89.

![](_img/p0169-06.png){width=682px}

**Illustration 88: Emplacements des ports de communication X0, X1 et X2 dans les châssis FK06-FK08**

<span id="page-170"></span>

![](_img/p0170-01.png){width=683px}

**Illustration 89: Emplacements des ports de communication X0, X1 et X2 dans les châssis FB09-FB12/FK09-FK12**

### 11.6.7 Connexion du panneau de commande (X8)

Le panneau de commande est généralement monté sur le variateur de fréquence. Le panneau de commande se connecte au variateur via le connecteur X8 sur la carte de l’interface.

![](_img/p0170-05.png){width=683px}

**Illustration 90: Emplacement du connecteur X8**

<span id="page-171"></span>

Il est également possible de monter le panneau de commande en externe avec un kit de montage de panneau de commande. Voir <u>5.5.4 Panneaux de commande et se reporter au</u> _Guide d’installation des kits de montage des panneaux de commande de la série iC7_ pour plus d’informations sur le montage externe des panneaux de commande.

### 11.6.8 Options d’extension fonctionnelle

Chaque variateur peut être équipé d’une à quatre options d’extension fonctionnelle supplémentaires, en fonction du châssis. Voir le <u>Tableau 81 pour plus d’informations. Les symboles suivants sont utilisés pour indiquer la disponibilité :</u>

- X indique une sélection standard.

- O indique une sélection en option.

- Un tiret (–) indique que la sélection n’est pas disponible.

Les options se trouvent dans les emplacements A-E. Pour plus d’informations sur les positions physiques détaillées des emplacements d’option, voir <u>7.3.1 Vue d’ensemble.</u>

Étant donné que les connexions à certaines positions d’option sont établies via d’autres options, les dépendances suivantes doivent être respectées lors de la conception du système :

- L’option à l’emplacement B nécessite une option à l’emplacement A.

- L’option à l’emplacement D nécessite une option à l’emplacement C.

- L’option à l’emplacement E nécessite des options à la fois à l’emplacement C et à l’emplacement D.

**REMARQUE**

**LORS DE LA COMMANDE DE CHÂSSIS FA02-FA05 SANS OPTION OU AVEC UNE SEULE OPTION, IL EST IMPORTANT DE BIEN RÉFLÉCHIR SI PLUS D’UNE OPTION SERA NÉCESSAIRE ULTÉRIEUREMENT.**

L’ajout d’options supplémentaires augmente la profondeur du variateur de fréquence.

- Pour garantir l’évolutivité, il est recommandé de prévoir une capacité de mise à niveau sur site à l’emplacement B (code +CBX0).

**Tableau 81: Nombre d’options disponibles pour différents châssis**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Châssis</strong></th><th><strong>Nb. d’options</strong></th><th><strong>Emplacement A</strong></th><th><strong>Emplacement B</strong></th><th><strong>Emplacement C</strong></th><th><strong>Emplacement D</strong></th><th><strong>Emplacement E</strong></th></tr>
<tr><td rowspan="9">IP20/UL type ouvert</td><td>FA02a</td><td>1</td><td>O</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>FA02b</td><td>2</td><td>O</td><td>O</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>FA03a</td><td>1</td><td>O</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>FA03b</td><td>3</td><td>O</td><td>O</td><td>O</td><td>–</td><td>–</td></tr>
<tr><td>FA04a</td><td>1</td><td>O</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>FA04b</td><td>3</td><td>O</td><td>O</td><td>O</td><td>–</td><td>–</td></tr>
<tr><td>FA05a</td><td>1</td><td>O</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>FA05b</td><td>4</td><td>O</td><td>O</td><td>O</td><td>O</td><td>–</td></tr>
<tr><td>FA06-FA12</td><td>4</td><td>O</td><td>–</td><td>O</td><td>O</td><td>O</td></tr>
<tr><td>IP21/UL type 1</td><td>FK06-FK12</td><td>4</td><td>O</td><td>–</td><td>O</td><td>O</td><td>O</td></tr>
<tr><td>IP54/IP55/UL type 12</td><td>FB09-FB12</td><td>4</td><td>O</td><td>–</td><td>O</td><td>O</td><td>O</td></tr>
</table>
</div>

<span id="page-172"></span>

La position des différents emplacements et les recommandations d’installation de câbles de commande pour des options d’extension fonctionnelle supplémentaires installées sur le variateur de fréquence sont indiquées au point <u>7.3.2 Emplacements d’option.</u>

Pour les châssis FA02b-FA05b, avec des options situées aux emplacements A et B, une plaque CEM supplémentaire est nécessaire pour prendre en charge les câbles de commande connectés.

Lors de l’installation des câbles de commande, les fils sont connectés aux connecteurs des options sélectionnées, et le câble est fixé (blindage connecté) dans la connexion à bride.

Pour plus de détails sur le câblage de commande des options, se reporter au _Manuel d’utilisation des options d’extension fonctionnelle de la série iC7_ .

### 11.6.9 Connexions des câbles de commande

Pour les châssis Fx06-Fx12, les connecteurs de commande sont situés comme indiqué sur l’Illustration 91. Le variateur est doté de points de jonction pour fixer la position des fils.

![](_img/p0172-07.png){width=578px}

**Illustration 91: Raccordements de la commande dans les châssis FK06-FK12**

### 11.6.10 Tailles des fils de commande et longueurs de dénudage

Les connexions s’effectuent en enfonçant un fil solide dans le connecteur. En cas d’utilisation d’un fil flexible (multiconducteur), il est recommandé d’utiliser des embouts. Lorsqu’un fil flexible est utilisé sans embout, le connecteur est poussé à l’aide d’un petit tournevis, comme indiqué sur l’Illustration 92. La taille maximale du tournevis est de 3 mm (2,5 mm pour les connecteurs X31 et X32).

<span id="page-173"></span>

![](_img/p0173-01.png){width=682px}

**Illustration 92: Insertion des fils dans le connecteur**

**Tableau 82: Dimensionnement des câbles pour les connecteurs X31, X32**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Type de fil</strong></th><th><strong>Section [mm<sup>2</sup> (AWG)]</strong></th><th><strong>Longueur de dénudage [mm (po)]</strong></th></tr>
<tr><td>Solide</td><td>0,2-1,5 (24-16)</td><td>10 (0,4)</td></tr>
<tr><td>Flexible</td><td>0,2-1,5 (24-16)</td><td>10 (0,4)</td></tr>
<tr><td>Flexible avec embout sans manchon en plastique</td><td>0,5-1,5 (20-16)</td><td>10 (0,4)</td></tr>
<tr><td>Flexible avec embout et manchon en plas-tique</td><td>0,5 (24)</td><td>10 (0,4)</td></tr>
</table>
</div>

**Tableau 83: Dimensionnement des câbles pour les connecteurs X11, X12, X61**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Type de fil</strong></th><th><strong>Section [mm<sup>2</sup> (AWG)]</strong></th><th><strong>Longueur de dénudage [mm (po)]</strong></th></tr>
<tr><td>Solide</td><td>0,2-2,5 (24-14)</td><td>10 (0,4)</td></tr>
<tr><td>Flexible</td><td>0,2-2,5 (24-14)</td><td>10 (0,4)</td></tr>
<tr><td>Flexible avec embout sans manchon en plastique</td><td>0,5-2,5 (20-14)</td><td>10 (0,4)</td></tr>
<tr><td>Flexible sans embout avec manchon en plastique</td><td>0,5-1 (20-17)</td><td>10 (0,4)</td></tr>
</table>
</div>

**Tableau 84: Dimensionnement des câbles pour les connecteurs X101, X102**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Type de fil</strong></th><th><strong>Section [mm<sup>2</sup> (AWG)]</strong></th><th><strong>Longueur de dénudage [mm (po)]</strong></th></tr>
<tr><td>Solide</td><td>0,2-2,5 (24-14)</td><td>10 (0,4)</td></tr>
<tr><td>Flexible</td><td>0,2-2,5 (24-14)</td><td>10 (0,4)</td></tr>
<tr><td>Flexible avec embout sans manchon en plastique</td><td>0,25-2,5 (24-14)</td><td>10 (0,4)</td></tr>
<tr><td>Flexible sans embout avec manchon en plastique</td><td>0,25-2,5 (24-14)</td><td>10 (0,4)</td></tr>
</table>
</div>

### 11.6.11 Raccordement du blindage de câble

Le blindage de câble doit être parfaitement en contact avec la bride CEM sur la plaque CEM. L’isolation du câble doit être enlevée et le blindage de câble doit être dégagé sur toute la longueur. Éviter les queues de cochon.

Pour les châssis FA02b-FA05b, deux plaques CEM sont utilisées.

<span id="page-174"></span>

![](_img/p0174-01.png){width=683px}

**Illustration 93: Raccordement correct du blindage de câble**

## 11.7 Considérations relatives à l’installation de la STO

En raison de l’isolation galvanique des entrées de sécurité, différentes connexions et polarités sont possibles dans le câblage.

Par exemple, raccorder un actionneur de sécurité aux bornes d’entrée de sécurité, et régler les références de tension comme indiqué sur l’Illustration 94 et l’Illustration 95. Les configurations avec le même niveau de tension sur les deux canaux (+24 V) sont pris en charge, mais aussi celles avec des niveaux de tension différents (+24 V et GND).

![](_img/p0174-06.png){width=683px}

**Illustration 94: Exemple de raccordement STO utilisant les mêmes polarités (canal A et canal B = 24 V)**

<span id="page-175"></span>

![](_img/p0175-02.png){width=682px}

**Illustration 95: Exemple de raccordement STO utilisant différentes polarités**

Pour plus d’informations sur la sécurité fonctionnelle, se reporter au _Manuel d’utilisation de la sécurité fonctionnelle des variateurs de fréquence de la série iC7_ .

<span id="page-176"></span>
