# 6.8 Installation conforme à CEM

## 6.8.1 Installation électrique - Précautions CEM

Ce chapitre fournit des directives d'installation des variateurs de fréquence selon les bonnes pratiques. Respecter ces directives de manière à être conforme à la norme EN 61800-3 Environnement premier. Si l'installation s'effectue selon la norme EN 61800-3 Environnement second, c.-à-d. pour des réseaux industriels ou dans une installation qui possède son propre transformateur, il est acceptable de s'écarter de ces directives, sans que cela ne soit recommandé. Voir aussi les sections chapitre 2.2 Marquage CE, chapitre 2.9 Généralités concernant les normes CEM et chapitre 2.9.2 Résultats des essais CEM.

## Règles de construction mécanique qui permettent de garantir une installation électrique conforme aux normes CEM

- N’utiliser que des câbles de moteur tressés blindés/armés et des câbles de commande tressés blindés/armés. Le blindage doit fournir une couverture minimale de 80 %. Le matériau du blindage doit être métallique, généralement (sans s'y limiter) du cuivre, de l'aluminium, de l'acier ou du plomb. Le câble secteur n'est soumis à aucune condition.

- Les installations utilisant des conduits métalliques rigides ne doivent pas nécessairement utiliser du câble blindé, mais le câble moteur doit être installé dans un conduit séparé des câbles de commande et secteur. La connexion complète du conduit entre le variateur de fréquence et le moteur est requise. La performance des conduits souples au regard des normes CEM varie beaucoup, et des informations doivent être obtenues auprès du fabricant.

- Éviter de terminer le blindage par des extrémités torsadées (queues de cochon). Une terminaison de ce type augmente l'impédance des hautes fréquences du blindage, ce qui réduit son efficacité dans les hautes fréquences. Utiliser des étriers de serrage basse impédance ou des presse-étoupe CEM à la place.

- Éviter, dans la mesure du possible, d'utiliser des câbles de moteur ou de commande non blindés/non armés dans les armoires renfermant le(s) variateur(s) de fréquence.

Laisser le blindage le plus près possible des connecteurs.

L'Illustration 6.62 montre un exemple d'installation électrique d'un variateur de fréquence IP20 conforme aux normes CEM. Le variateur de fréquence a été inséré dans une armoire d'installation avec contacteur de sortie et connecté à un PLC qui, dans cet exemple, est installé dans une armoire séparée. Un autre mode d'installation peut assurer une performance conforme aux normes CEM, pourvu que les directives de bonnes pratiques ci-dessus soient respectées.

Si l'installation n'est pas exécutée selon les directives et lorsque des câbles et fils de commande non blindés sont utilisés, certaines conditions d'émission ne sont pas remplies, bien que les conditions d'immunité soient, elles, respectées. Voir le chapitre chapitre 2.9.2 Résultats des essais CEM.

- Raccorder le blindage/le conduit à la terre aux deux extrémités pour les câbles du moteur ainsi que pour les câbles de commande. Dans certains cas, il est impossible de connecter le blindage aux deux extrémités. Dans ce cas, connecter le blindage au variateur de fréquence. Voir aussi le chapitre chapitre 6.8.3  Mise à la terre des câbles de commande blindés.

<span id="page-134"></span>

![](../_img/p0134-02.png){width=529px}

**Illustration 6.62 Installation électrique d'un variateur de fréquence dans une armoire conforme aux normes CEM**

<span id="page-135"></span>

## Manuel de configuration

![](../_img/p0135-03.png){width=307px}

**Illustration 6.63 Schéma de raccordement électrique**

## 6.8.2 Utilisation de câbles conformes CEM

Danfoss recommande les câbles blindés/armés tressés pour assurer aux câbles de commande une immunité conforme aux normes CEM et aux câbles moteur une émission conforme aux normes CEM.

La capacité d'un câble à réduire le rayonnement de bruit électrique est déterminée par l'impédance de transfert (ZT). Le blindage des câbles est généralement conçu pour réduire le transfert de bruit électrique ; cependant, un blindage avec une valeur d'impédance de transfert (ZT) plutôt faible est plus efficace qu'un blindage avec une valeur d'impédance de transfert (ZT) plus élevée.

L'impédance de transfert ZT est rarement indiquée par les fabricants de câbles, mais il est souvent possible de faire une estimation de ZT en évaluant la construction physique du câble.

## Elle peut être évaluée sur la base des facteurs suivants :

- Conductibilité du matériel blindé

- Résistance de contact entre les différents conducteurs de blindage

- Couverture du blindage, c'est-à-dire la surface physique du câble recouverte par le blindage, souvent indiquée en pourcentage

- Type de blindage, c'est-à-dire tressé ou torsadé

- a. Blindage aluminium sur fil en cuivre

- b. Fil de cuivre tressé ou fil d'acier armé

- c. Fil de cuivre tressé en une seule couche avec divers taux de couverture de blindage C'est le câble de référence Danfoss typique.

- d. Fil cuivré tressé en deux couches

- e. Deux couches de fil cuivré avec couche intermédiaire magnétique, blindée/armée

- f. Câble gainé de cuivre ou d'acier

- g. Conduite de plomb avec 1,1 mm d'épaisseur de paroi

![](../_img/p0135-21.png){width=307px}

**Illustration 6.64 Impédance de transfert**

<span id="page-136"></span>

## 6.8.3 Mise à la terre des câbles de commande blindés

## Blindage correct

La méthode privilégiée dans la plupart des cas consiste à sécuriser le contrôle et les câbles avec des étriers de blindage à chaque extrémité pour garantir le meilleur contact de câble haute fréquence possible.

Si le potentiel de la terre entre le variateur de fréquence et le PLC est différent, du bruit électrique peut se produire et nuire à l'ensemble du système. Remédier à ce problème en installant un câble d'égalisation à côté du câble de commande. Section min. du câble : 16 mm<sup>2</sup> .

![](../_img/p0136-07.png){width=157px}

**Illustration 6.65 Câble de commande avec câble d'égalisation**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1</td><td>Min. 16 mm<sup>2</sup></td></tr>
<tr><td>2</td><td>Câble d'égalisation</td></tr>
</table>
</div>

**Tableau 6.40 Légende de l'Illustration 6.65**

## Boucles de mise à la terre de 50/60 Hz

En présence de câbles de commande très longs, des boucles de mise à la terre peuvent se produire. Pour remédier à ce problème, relier l'une des extrémités du blindage à la terre via un condensateur 100 nF (fils courts).

![](../_img/p0136-13.png){width=157px}

## Éviter le bruit CEM sur la communication série

Cette borne est reliée à la terre via une liaison RC interne. Utiliser une paire torsadée afin de réduire l'interférence entre les conducteurs.

![](../_img/p0136-16.png){width=157px}

**Illustration 6.67 Câbles à paire torsadée**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1</td><td>Min. 16 mm<sup>2</sup></td></tr>
<tr><td>2</td><td>Câble d'égalisation</td></tr>
</table>
</div>

**Tableau 6.41 Légende de l'Illustration 6.67**

La connexion à la borne 61 peut éventuellement être omise :

![](../_img/p0136-21.png){width=225px}

*Illustration 6.68 Borne 61 non reliée*

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1</td><td>Min. 16 mm<sup>2</sup></td></tr>
<tr><td>2</td><td>Câble d'égalisation</td></tr>
</table>
</div>

**Illustration 6.66 Écran-terre connecté à un condensateur de 100 nF**

<span id="page-137"></span>

## 6.8.4 Commutateur RFI

## Alimentation secteur isolée de la terre

Si le variateur de fréquence est alimenté par une source électrique isolée de la terre (réseau IT, delta variable) ou réseau TT/TNS, il est recommandé de désactiver (OFF) le commutateur RFI via le par. 14-50 Filtre RFI. Sur OFF, les condensateurs internes entre le châssis (terre), le filtre RFI d'entrée et le circuit intermédiaire sont coupés. Comme le commutateur RFI est désactivé, le variateur de fréquence ne peut pas atteindre de performance CEM optimale.

En ouvrant le commutateur du filtre RFI, les courants de fuite à la terre sont également réduits, mais pas les courants de fuite élevés provoqués par la commutation de l'onduleur. Il est important d'utiliser les moniteurs d'isolation pouvant être utilisés avec les composants électroniques (CEI 61557-8), de type Deif SIM-Q, Bender IRDH 275/375 ou similaire par exemple.

Voir aussi la note applicative VLT sur réseau IT.

**AVIS!**

**Si le commutateur RFI est désactivé et si le variateur de fréquence fonctionne sur des réseaux isolés, les défauts de terre peuvent entraîner une charge du circuit intermédiaire et endommager le condensateur CC ou réduire la durée de vie du produit.**
