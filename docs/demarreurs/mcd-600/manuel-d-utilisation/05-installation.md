# 5 Installation

## 5.1 Consignes de sécurité

Voir le chapitre 2.3 Précautions de sécurité pour connaître les consignes de sécurité générales.

## A V E R T I S S E M E N T

#### TENSION INDUITE

La tension induite des câbles moteur de sortie acheminés ensemble peut charger les condensateurs de l’équipement, même lorsque l’équipement est hors tension et verrouillé. Le fait de ne pas acheminer les câbles du moteur de sortie séparément ou de ne pas utiliser de câbles blindés peut entraîner le décès ou des blessures graves.

- Acheminer séparément les câbles du moteur de sortie.

- Utiliser des câbles blindés.

## A V E R T I S S E M E N T

#### DÉMARRAGE IMPRÉVU

Lorsque le démarreur progressif est connecté au secteur CA, à l’alimentation CC ou est en répartition de la charge, le moteur peut démarrer à tout moment. Un démarrage imprévu pendant la programmation, une opération de maintenance ou des travaux de réparation peut entraîner la mort, des blessures graves ou des dégâts matériels. Le moteur peut être démarré par un commutateur externe, un ordre de bus de terrain, un signal de référence d’entrée, à partir du LCP ou suite à la suppression d’une condition de panne.

- Activer la touche [Off/Reset] sur le LCP avant de programmer les paramètres.

- Déconnecter le démarreur progressif du secteur.

- Câbler et assembler entièrement le démarreur progressif, le moteur et tous les équipements entraînés avant de connecter le démarreur progressif au secteur CA, à l’alimentation CC ou en répartition de la charge.

- Adapter l’alimentation au démarreur progressif à l’aide d’un commutateur isolant et d’un dispositif de coupure (p. ex. : un contacteur de puissance) pouvant être commandés par l’intermédiaire d’un système de sécurité externe (p. ex. : un arrêt d’urgence ou un détecteur de défaut).

## 5.2 Source de commande

Démarrer et arrêter le démarreur progressif via les entrées digitales, le LCP 601 à distance, le réseau de communication, la carte métier ou le démarrage/l’arrêt automatique programmé. Configurer l’origine de la commande via Outils de configuration ou via le paramètre 1-1 Origine commande.

Si le LCP à distance est installé, la touche [CMD/Menu] permet d’accéder directement à la fonction « Origine commande » dans les Outils de config.

## 5.3 Configuration du démarreur progressif

#### Procédure

**1.** Monter le démarreur progressif. Voir le chapitre 3.7 Installation physique/dégagements de refroidissement.

**2.** Connecter le câblage de commande. Voir le chapitre 5.4.1 Bornes d’entrée.

**3.** Appliquer une tension de commande au démarreur progressif.

**4.** Configurer l’application (répertoriée dans le menu Config. rapide) :

   - **a.** Appuyer sur [Menu].

   - **b.** Appuyer sur la touche [Menu/Store] pour ouvrir le menu de configuration rapide.

   - **c.** Faire défiler la liste pour trouver l’application.

   - **d.** Appuyer sur la touche [Menu/Store] pour commencer le processus de configuration. Voir le chapitre 5.11 Configu-ration rapide.

**5.** Configurer l’application (non répertoriée dans le menu Config. rapide) :

   - **a.** Appuyer sur la touche [Back] pour revenir au menu.

   - **b.** Appuyer sur [▿] pour faire défiler le menu principal et appuyer sur la touche [Menu/Store].

<span id="page-34"></span>

![](_img/p0034-02.png){width=68px}

### Manuel d’utilisation

   - **c.** Faire défiler jusqu’à Informations moteur, appuyer deux fois sur la touche [Menu/Store] et modifier le paramètre 1-2 I nom. moteur.

   - **d.** Régler le paramètre 1-2 I nom. moteur pour qu’il corresponde au courant de pleine charge du moteur (FLC). **e.** Appuyer sur la touche [Menu/Store] pour enregistrer le réglage.

**6.** Appuyer plusieurs fois sur la touche [Back] pour fermer le menu principal.

**7.** (Facultatif) Utiliser les outils de simulation intégrés pour vérifier que le câblage de commande est correctement raccordé. Voir le chapitre 6.5 Simulation function.

**8.** Éteindre le démarreur progressif.

**9.** Raccorder les câbles du moteur aux bornes de sortie 2/T1, 4/T2, 6/T3 du démarreur progressif.

**10.** Raccorder les câbles de l’alimentation secteur aux bornes d’entrée 1/L1, 3/L2, 5/L3 du démarreur progressif. Voir le chapitre5.7 Terminaisons électriques.

Le démarreur progressif est maintenant prêt à commander le moteur.

## 5.4 Entrées

## A T T E N T I O N

Les entrées de commande sont alimentées par le démarreur progressif. Ne pas appliquer de tension externe aux bornes d’entrées de commande.

## R E M A R Q U E

Les câbles vers les entrées de commande doivent être séparés du câblage de la tension secteur et du moteur.

### 5.4.1 Bornes d’entrée

![](_img/p0034-18.png){width=399px}

**Illustration 7: Bornes d’entrée**

<span id="page-35"></span>

![](_img/p0035-02.png){width=68px}

### Manuel d’utilisation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>TER-05, TER-06</td><td>Entrée de la thermistance du moteur</td><td>DI-A, COM+</td><td>Entrée programmable A (par défaut = déclenche-ment d’entrée NO)</td></tr>
<tr><td>RESET, COM+</td><td>Entrée de reset</td><td>DI-B, COM+</td><td>Entrée programmable B (par défaut = déclenche-ment d’entrée NO)</td></tr>
<tr><td>START, COM+</td><td>Entrée de démarrage/d’arrêt</td><td></td><td>Port USB (pour lecteur flash, pas de connexion PC di-recte)</td></tr>
</table>
</div>

### 5.4.2 Thermistance du moteur

Les thermistances du moteur peuvent être directement raccordées au VLT® Soft Starter MCD 600. Le démarreur progressif s’arrête lorsque la résistance du circuit de thermistance dépasse les 3,6 kΩ environ ou chute sous les 20 Ω.

Les thermistances doivent être câblées en série. Le circuit de thermistance doit être passé dans un câble blindé et doit être électriquement isolé de la terre et de tous les autres circuits d’alimentation et de commande.

## R E M A R Q U E

L’entrée thermistance est désactivée par défaut, mais s’active automatiquement lorsqu’une thermistance est détectée. Si des thermistances ont déjà été raccordées au MCD 600, mais ne sont plus nécessaires, utiliser la fonction « Reset sonde therm » pour désactiver la thermistance. Cette fonction est accessible via le menu Outils de config.

### 5.4.3 Démar./Arrêt

Le VLT® Soft StarterMCD 600 requiert une commande à 2 fils.

![](_img/p0035-12.png){width=226px}

**Illustration 8: Câblage de commande Démar./Arrêt**

- A Reset

- B Marche/arrêt

## A T T E N T I O N

#### TENTATIVE DE DÉMARRAGE

Si l’entrée de démarrage est fermée lorsque la tension de commande est appliquée, le démarreur progressif tente de démarrer.

- Vérifier que l’entrée de démarrage/d’arrêt est ouverte avant d’appliquer la tension de commande.

## R E M A R Q U E

Le MCD 600 n’accepte les commandes provenant des entrées de commande que si le paramètre 1-1 Origine commande est réglé sur Entrée logique.

### 5.4.4 Reset/Verrouillage Dém.

L’entrée de reset (RESET, COM+) est normalement fermée par défaut. Le démarreur progressif ne démarre pas si l’entrée de reset est ouverte. L’écran affiche alors Pas prêt.

Si le reset s’ouvre alors que le démarreur progressif est en marche, ce dernier coupe l’alimentation et permet au moteur de s’arrêter en roue libre.

<span id="page-36"></span>

![](_img/p0036-02.png){width=68px}

### Installation

## R E M A R Q U E

L’entrée de reset peut être configurée pour être normalement ouverte ou normalement fermée. Effectuer la sélection au paramètre 7-9 Logiq. reset/actif.

### 5.4.5 Entrées programmables

Les entrées programmables (DI-A, COM+ et DI-V, COM+) permettent à un équipement externe de commander le démarreur progressif. Le fonctionnement des entrées programmables est commandé par les paramètres 7-1 à 7-8.

### 5.4.6 Port USB

Le port USB peut être utilisé pour télécharger un fichier de configuration sur le démarreur progressif ou pour télécharger le réglage des paramètres et les informations du journal des événements à partir du démarreur progressif. Voir 6.7 Enreg & charg USB pour plus de précisions.

## 5.5 Sorties

### 5.5.1 Bornes de sortie

![](_img/p0036-12.png){width=644px}

**Illustration 9: Bornes de sortie**

![](_img/p0036-14.png){width=587px}

### 5.5.2 Sortie analogique

Le VLT® Soft Starter MCD 600 dispose d’une sortie analogique qui peut être raccordée à un équipement connexe pour surveiller la performance du moteur. Le fonctionnement de la sortie analogique est contrôlé par les paramètres 9-1 à 9-4.

<span id="page-37"></span>

![](_img/p0037-03.png){width=68px}

### 5.5.3 Sortie de contacteur principal

La sortie de contacteur principal (13, 14) se ferme lorsque le démarreur progressif reçoit une commande de démarrage et reste fermé pendant que le démarreur progressif commande le moteur (jusqu’à ce que le moteur s’arrête en roue libre ou jusqu’à la fin d’un arrêt progressif). La sortie de contacteur principal s’ouvre également si le démarreur progressif s’arrête.

## R E M A R Q U E

Utiliser le paramètre 20-8 Mode dispositif de déclenchement pour configurer le démarreur progressif à utiliser avec un contacteur principal ou un disjoncteur.

- Pour une utilisation avec un contacteur principal, utiliser le réglage par défaut Inactif.

- Pour une utilisation avec un disjoncteur, régler le paramètre 2-8 Mode dispositif de déclenchement sur Actif.

![](_img/p0037-10.png){width=637px}

*Illustration 10: Démarreur progressif installé avec contacteur principal*

**Illustration 11: Démarreur progressif installé avec un relais de déclenchement et un disjoncteur**

#### Q1 Disjoncteur

## R E M A R Q U E

Certaines bobines de contacteurs électroniques ne conviennent pas à la commutation directe avec des relais montés sur carte de circuits imprimés. Contacter le fabricant/fournisseur du contacteur pour en confirmer la compatibilité.

<span id="page-38"></span>

![](_img/p0038-03.png){width=68px}

### 5.5.4 Sortie de contacteur de bipasse

La sortie de contacteur de bipasse (03, 04) se ferme lorsque le démarrage progressif est terminé (lorsque le courant de démarrage chute en dessous de 120 % du courant de pleine charge programmé du moteur) et reste fermée jusqu’au début d’un arrêt (arrêt progressif ou arrêt en roue libre).

## R E M A R Q U E

Cette sortie n’est disponible que sur les modèles MCD6-0590C~MCD6-1134C.

## R E M A R Q U E

Si un démarreur progressif sans bipasse est installé avec un contacteur de bipasse externe, le courant nominal du démarreur progressif change. Activer le paramètre 20-7 Bipasse externe pour augmenter le courant nominal maximal et ajuster le modèle thermique du démarreur progressif.

### 5.5.5 Sorties programmables

Les sorties programmables (21, 22, 23 et 33, 34) peuvent signaler l’état du démarreur progressif ou commander un équipement connexe.

Le fonctionnement des sorties programmables est commandé par les paramètres 8-1 à 8-6.

## 5.6 Tension de commande

### 5.6.1 Bornes de tension de commande

![](_img/p0038-15.png){width=284px}

![](_img/p0038-16.png){width=365px}

**Illustration 12: Bornes de tension de commande**

Connecter l’alimentation de commande en fonction de la tension d’alimentation utilisée.

- MCD6-xxxxB-xx-CV2 (110-120 V CA) : A8, A9.

- MCD6-xxxxB-xx-CV2 (220-240 V CA) : A7, A9.

- MCD6-xxxxB-xx-CV1 (24 V CA/CC) : A8, A9.

<span id="page-39"></span>

![](_img/p0039-02.png){width=68px}

### Manuel d’utilisation

Équiper l’alimentation du circuit de commande (A7, A8, A9) d’une protection contre les surcourants du circuit de dérivation ou d’une protection supplémentaire contre les surcourants, conformément aux réglementations électriques applicables sur le lieu d’installation.

## 5.7 Terminaisons électriques

## A V E R T I S S E M E N T

#### RISQUE DE CHOC ÉLECTRIQUE

Les modèles MCD6-0144B à MCD6-1250B et MCD6 0590C à MCD6-1134C sont certifiés IP00 et présentent un risque d’électrocu-

tion en cas de contact avec les bornes.

- Installer un kit de protège-doigts sur le démarreur progressif.

- Installer les démarreurs progressifs dans un boîtier ou

- installer un cache, par exemple un cache en plexiglas, pour éviter de toucher les bornes.

Sur les châssis de taille S1 et S2, les bornes d’entrée et de sortie d’alimentation pour VLT® Soft StarterMCD 600 sont situées au bas de l’unité. Sur le châssis de taille S3, l’entrée de puissance se trouve en haut et la sortie de puissance en bas.

![](_img/p0039-14.png){width=645px}

**Illustration 13: Bornes d’entrée et de sortie pour les terminaisons électriques**

- Les modèles MCD6-0020B~MCD6-0129B ont recours à des brides de serrage. Utiliser des conducteurs massifs ou torsadés en cuivre, prévus pour une température égale ou supérieure à 75 °C (167 °F).

- Les modèles MCD6-0144B~MCD6-1250B et MCD6-0160C~MCD6-1134C utilisent des jeux de barre. Utiliser des conducteur en cuivre ou en aluminium, massifs ou torsadés, prévus pour une température de 60/75 °C (140/167 °F).

- Les modèles MCD6-0654B~MCD6-1250B/MCD6-0160C~MCD6-1134C utilisent des jeux de barre. Les bornes d’entrée se trouvent en haut de l’unité et les bornes de sortie en bas.

- Les modèles MCD6-0590C~MCD6-1134C disposent de bornes de bipasse dédiées si le démarreur progressif est installé avec un contacteur de bipasse externe. Les jeux de barres de bipasse se trouvent en haut de l’unité et sont étiquetées T1B, T2B, T3B.

## R E M A R Q U E

Lors du raccordement des terminaisons électriques, nettoyer soigneusement la surface de contact (à l’aide d’une toile émeri ou d’une brosse en acier inoxydable) et utiliser un matériau approprié afin d’empêcher la corrosion.

<span id="page-40"></span>

![](_img/p0040-02.png){width=68px}

### Manuel d’utilisation

**Tableau 21: Terminaisons électriques, modèles MCD6-0020B à MCD6-0129B**

![](_img/p0040-05.png){width=663px}

*Tableau 22: Terminaisons électriques, MCD6-0144B~MCD6-0244B, MCD6-0287B~MCD6-0579B et MCD6-0160C~MCD6-0448C*

**Tableau 23: Terminaisons électriques, 0654B~1250B et 0590C~1134C**

![](_img/p0040-07.png){width=663px}

### 5.7.1 Connecteurs de câblage

Sélectionner un connecteur en fonction de la taille du fil, du matériel et des exigences de l’application.

#### 5.7.1.1 Modèles MCD6-0144B~MCD6-0579B

Pour les modèles MCD6-0144B à MCD6-0579B, un connecteur à compression est recommandé. L’outil de sertissage recommandé est le TBM8-750.

<span id="page-41"></span>

![](_img/p0041-03.png){width=68px}

## R E M A R Q U E

Le modèle de bipasse interne S3 comporte 6 jeux de barres (x3 pour alimentation CA, x3 pour sortie moteur), ce qui signifie que 2 x 157G0203 sont nécessaires. Les modèles S3 avec bipasse externe comportent 9 barres bus (x3 pour entrée CA, x3 pour bipasse, x3 pour sortie moteur), ce qui signifie que 3 x 157G0203 sont nécessaires.

**Tableau 24: Cosses recommandées**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Modèle</strong></th><th><strong>Exemple de connecteur – câble en aluminium</strong></th><th><strong>Exemple de connecteur – câble en cuivre</strong></th></tr>
<tr><td>MCD6-0144B</td><td>61162</td><td>60150</td></tr>
<tr><td>MCD6-0171B</td><td>61165</td><td>60156</td></tr>
<tr><td>MCD6-0194B</td><td rowspan="2">61171</td><td rowspan="2">60165</td></tr>
<tr><td>MCD6-0244B</td></tr>
<tr><td>MCD6-0287B</td><td>61162</td><td>60150</td></tr>
</table>
</div>

#### 5.7.1.2 Modèles MCD6-0654B~MCD6-1250B et MCD6-0590C~MCD6-1134C

Pour les modèles MCD6-0144B à MCD6-0579B, un connecteur à compression est recommandé. L’outil de sertissage recommandé est le TBM8-750.

## R E M A R Q U E

Une cosse à borne est recommandée pour les modèles MCD6-0654B~MCD6-1250B et MCD6-0590C~MCD6-1134C. La cosse recommandée est TCAL125. Pour utiliser une cosse, ces modèles nécessitent un jeu de barres 175G0203.

- Les MCD6-0654B~MCD1250B comportent 6 barres bus (x3 pour entrée CA, x3 pour sortie moteur) et nécessitent 2 x 157G0203.

- Les MCD6-0590C~MCD6-1134C comportent 9 barres bus (x3 pour entrée CA, x3 pour bipasse, x3 pour sortie moteur) et nécessitent 3 x 157G0203.

**Tableau 25: Cosses recommandées**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Modèle</strong></th><th><strong>Exemple de connecteur – câble en aluminium</strong></th><th><strong>Exemple de connecteur – câble en cuivre</strong></th></tr>
<tr><td>MCD6-0352B</td><td rowspan="2">61165</td><td>60156</td></tr>
<tr><td>MCD6-0410B</td><td>60156</td></tr>
<tr><td>MCD6-0527B</td><td rowspan="2">61178</td><td rowspan="2">60171</td></tr>
<tr><td>MCD6-0579B</td></tr>
</table>
</div>

## 5.8 Contacteur de bipasse externe

Les modèles MCD6-0590C~MCD6-1134C disposent de bornes de bipasse dédiées qui permettent aux fonctions de protection et de surveillance du démarreur progressif de fonctionner même lorsque ce dernier est bipassé.

Utiliser la sortie de contacteur de bipasse (03, 04) pour commander le bipasse externe.

## A V E R T I S S E M E N T

#### RISQUE DE CHOC ÉLECTRIQUE

Lorsque le démarreur progressif est câblé avec une configuration en triangle intérieur, une partie des enroulements du moteur est toujours raccordée au réseau puissance (même lorsque le démarreur progressif est hors tension). Cette situation peut entraîner la mort ou des blessures graves.

- Toujours installer un contacteur principal ou un disjoncteur avec dispositif de déclenchement lorsque le démarreur progressif est raccordé avec une configuration en triangle intérieur.

<span id="page-42"></span>

![](_img/p0042-02.png){width=68px}

### Installation

## R E M A R Q U E

Les modèles MCD6-0160C~MCD6-0448C ne conviennent pas à une installation avec un contacteur de bipasse externe.

## R E M A R Q U E

Si un démarreur progressif sans bipasse est installé avec un contacteur de bipasse externe, le courant nominal du démarreur progressif change. Activer le paramètre 20-7 Bipasse externe pour augmenter le courant nominal maximal et ajuster le modèle thermique du démarreur progressif.

## 5.9 Raccordement du moteur

Le VLT® Soft Starter MCD 600 peut être raccordé au moteur en ligne ou en triangle intérieur (également appelé connexion à 3 fils et 6 fils). En cas de raccordement en triangle intérieur, saisir le courant de pleine charge (FLC) pour le paramètre 1-2 I nom. moteur. Le MCD 600 détecte automatiquement si le moteur est raccordé en ligne ou en triangle intérieur et calcule le bon niveau de courant du triangle intérieur.

## R E M A R Q U E

Si le démarreur progressif ne détecte pas le raccordement du moteur correctement, utiliser le paramètre 20-6 Raccordement mot.

### 5.9.1 Installation en ligne, bipasse interne

![](_img/p0042-13.png){width=346px}

**Illustration 14: Câblage d’une installation en ligne**

K1 Contacteur principal (fortement recommandé) 13, 14 Sortie de contacteur principal F1 Fusibles ou disjoncteur

### 5.9.2 Installation en ligne, bipasse externe

Les modèles MCD6-0590C~MCD6-1134C disposent de bornes de bipasse dédiées qui permettent aux fonctions de protection et de surveillance du démarreur progressif de fonctionner même lorsque ce dernier est bipassé. Les jeux de barres de bipasse se trouvent en haut de l’unité et sont étiquetées T1B, T2B, T3B.

<span id="page-43"></span>

![](_img/p0043-02.png){width=68px}

### Manuel d’utilisation

Le contacteur de bipasse doit être raccordé aux bornes de bipasse et commandé par la sortie de contacteur de bipasse (bornes 03, 04) du démarreur progressif.

![](_img/p0043-05.png){width=460px}

- K1 Contacteur principal (fortement recommandé) 13, 14 Sortie de contacteur principal K2 Contacteur de bipasse 03, 04 Sortie de contacteur de bipasse

- F1 Fusibles ou disjoncteur

### 5.9.3 Installation en triangle intérieur, bipasse interne

![](_img/p0043-09.png){width=408px}

**Illustration 15: Câblage d’une installation en triangle intérieur**

<span id="page-44"></span>

![](_img/p0044-01.png){width=68px}

### Manuel d’utilisation

### Installation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>K1 Contacteur principal<br>F1 Fusibles ou disjoncteur</td><td>13, 14 Sortie de contacteur principal</td></tr>
</table>
</div>

### 5.9.4 Installation en triangle intérieur, bipasse externe

Les modèles MCD6-0590C~MCD6-1134C disposent de bornes de bipasse dédiées qui permettent aux fonctions de protection et de surveillance du démarreur progressif de fonctionner même lorsque ce dernier est bipassé.

Les jeux de barres de bipasse se trouvent en haut de l’unité et sont étiquetées T1B, T2B, T3B.

![](_img/p0044-08.png){width=644px}

**Illustration 16: Câblage de l’installation en triangle intérieur, bipasse externe**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>K1 Contacteur principal<br>K2 Contacteur de bipasse (externe)<br>F1 Fusibles ou disjoncteur</td><td>13, 14 Sortie de contacteur principal<br>03, 04 Sortie de contacteur de bipasse</td></tr>
</table>
</div>

### 5.9.5 Terminaisons de terre

Les modèles MCD6-0654B~MCD6-1250B/MCD6-0590C~MCD6-1134C disposent d’une borne de terre de chaque côté du démarreur progressif, près du coin arrière supérieur. L’un ou l’autre point de mise à la terre peut être utilisé.

Les modèles MCD6-0020B~MCD6-0579B/MCD6-0160C~MCD6-0448C ne nécessitent pas de connexion de terre de protection. Toutes les pièces conductrices internes sont entièrement enfermées dans un boîtier extérieur non conducteur.

## 5.10 Installations classiques

### 5.10.1 Installation avec bipasse interne

Le VLT® Soft Starter MCD 600 est installé avec un contacteur principal (caractéristique AC3). La tension de commande doit être fournie depuis le côté entrée du contacteur.

<span id="page-45"></span>

![](_img/p0045-02.png){width=68px}

### Manuel d’utilisation

Le contacteur principal est commandé par la sortie de contacteur principal (13, 14).

![](_img/p0045-05.png){width=456px}

**Illustration 17: Exemple d’installation avec bipasse interne**

<span id="page-46"></span>

![](_img/p0046-01.png){width=68px}

### Manuel d’utilisation

### Installation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1</td><td>Alimentation triphasée</td><td>F1</td><td>Fusibles ou disjoncteur</td></tr>
<tr><td>2<br>3</td><td>Moteur<br>Tension de commande (démarreur progressif)</td><td>RESET, COM+ (S1)</td><td>Reset</td></tr>
<tr><td>4<br>5<br>6<br>7</td><td>Entrées digitales<br>Entrée thermistance du moteur<br>Sorties relais<br>Sortie analogique</td><td>START, COM+ (S2) DI-A, COM+</td><td>Démarrage/arrêt<br>Entrée programmable A (par défaut = déclenche-ment d’entrée NO)</td></tr>
<tr><td>8<br>9<br>10</td><td>Tension de commande (équipement externe) Voyants lumineux<br>Port d’extension de la carte métier/communications</td><td>DI-B, COM+ TER-05, TER-06</td><td>Entrée programmable B (par défaut = déclenche-ment d’entrée NO)<br>Entrée thermistance du moteur</td></tr>
<tr><td>K1</td><td>Contacteur principal</td><td>13, 14 21, 22, 23<br>33, 34 AO-07, AO-08</td><td>Sortie de contacteur principal<br>Sortie relais A (par défaut = Régime établi)<br>Sortie relais B (par défaut = Régime établi)<br>Sortie analogique</td></tr>
</table>
</div>

### 5.10.2 Installation en bipasse externe

Le démarreur progressif est installé avec un contacteur principal (caractéristique AC3) et un contacteur de bipasse externe. Pour bipasser le démarreur progressif en cours de fonctionnement, utiliser un contacteur de bipasse externe avec une caractéristique AC1. Pour contourner entièrement le démarreur progressif (pour permettre un démarrage direct sur secteur si le démarreur progressif est endommagé), utiliser un contacteur de bipasse externe avec une caractéristique AC3.

<span id="page-47"></span>

![](_img/p0047-02.png){width=68px}

### Manuel d’utilisation

Utiliser la sortie de contacteur principal (13, 14) pour commander le contacteur principal. Utiliser la sortie de contacteur de bipasse (03, 04) pour commander le bipasse externe.

![](_img/p0047-05.png){width=607px}

**Illustration 18: Exemple d’installation en bipasse externe**

<span id="page-48"></span>

![](_img/p0048-02.png){width=68px}

### Manuel d’utilisation

|1|Alimentation triphasée|F1|Fusibles ou disjoncteur|
|---|---|---|---|
|2|Moteur|RESET,<br>COM+|Reset|
|3|Tension de commande (démarreur progressif)|(S1)||
|4|Entrées digitales|START,|Démarrage/arrêt|
|5|Entrée thermistance du moteur|COM+<br>(S2)||
|6|Sorties relais|DI-A,|Entrée programmable A (par défaut = déclenche-|
|7|Sortie analogique|COM+|ment d’entrée NO)|
|8|Tension de commande (équipement externe)|DI-B,<br>COM+|Entrée programmable B (par défaut = déclenche-<br>ment d’entrée NO)|
|9|Voyants lumineux|TER-05,|Entrée thermistance du moteur|
|10|Port d’extension de la carte métier/des communica-<br>tions|TER-06<br>13, 14|Sortie de contacteur principal|
|K1|Contacteur principal|21, 22,|Sortie relais A (par défaut = Régime établi)|
|K2|Contacteur de bipasse (externe)|23||
|||33, 34|Sortie relais B (par défaut = Régime établi)|
|||03, 04|Sortie de contacteur de bipasse|
|||AO-07,<br>AO-08|Sortie analogique|

## 5.11 Configuration rapide

La fonction « Configuration rapide » facilite la configuration du démarreur progressif pour les applications courantes. Le VLT® Soft Starter MCD 600 guide l’utilisateur parmi les paramètres d’installation les plus courants et suggère un réglage type pour l’application. Ajuster chaque paramètre pour qu’il corresponde précisément aux exigences requises.

Tous les autres paramètres conservent leur valeur par défaut. Pour modifier d’autres valeurs de paramètres ou revoir les réglages par défaut, utiliser le menu principal (voir le chapitre 10.4 Liste des paramètres pour en savoir plus à cet égard).

Toujours régler le paramètre 1-2 I nom. moteur pour qu’il corresponde au courant de pleine charge (FLC) de la plaque signalétique du moteur.

**Tableau 26: Réglages suggérés pour les applications courantes**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Application</strong></th><th><strong>Mode démar-rage</strong></th><th><strong>Tps rampe démar. [s]</strong></th><th><strong>Cou-rant in-itial [%]</strong></th><th><strong>Limite de cou-rant [%]</strong></th><th><strong>Profil dém prog</strong></th><th><strong>Mode d’arrêt</strong></th><th><strong>Temps d’arrêt [s]</strong></th><th><strong>Profil ar-rêt prog</strong></th></tr>
<tr><td>Pompe centri-fuge</td><td>Contrôle pro-gressif</td><td>10</td><td>200</td><td>500</td><td>Accel. rap-ide</td><td>Contrôle pro-gressif</td><td>15</td><td>Décel. lente</td></tr>
<tr><td>Pompe immer-gée</td><td>Contrôle pro-gressif</td><td>3</td><td>200</td><td>500</td><td>Accel. rap-ide</td><td>Contrôle pro-gressif</td><td>3</td><td>Décel. lente</td></tr>
<tr><td>Pompe hydrauli-que</td><td>Courant con-stant</td><td>2</td><td>200</td><td>350</td><td>n/a</td><td>Arrêt roue libre</td><td>n/a</td><td>n/a</td></tr>
<tr><td>Ventil. régulé</td><td>Courant con-stant</td><td>2</td><td>200</td><td>350</td><td>n/a</td><td>Arrêt roue libre</td><td>n/a</td><td>n/a</td></tr>
<tr><td>Ventil. non rég-ulé</td><td>Courant con-stant</td><td>2</td><td>200</td><td>450</td><td>n/a</td><td>Arrêt roue libre</td><td>n/a</td><td>n/a</td></tr>
<tr><td>Compresseur à vis</td><td>Courant con-stant</td><td>2</td><td>200</td><td>400</td><td>n/a</td><td>Arrêt roue libre</td><td>n/a</td><td>n/a</td></tr>
</table>
</div>

<span id="page-49"></span>

![](_img/p0049-01.png){width=68px}

### Manuel d’utilisation

### Installation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Application</strong></th><th><strong>Mode démar-rage</strong></th><th><strong>Tps rampe démar. [s]</strong></th><th><strong>Cou-rant in-itial [%]</strong></th><th><strong>Limite de cou-rant [%]</strong></th><th><strong>Profil dém prog</strong></th><th><strong>Mode d’arrêt</strong></th><th><strong>Temps d’arrêt [s]</strong></th><th><strong>Profil ar-rêt prog</strong></th></tr>
<tr><td>Compresseur piston</td><td>Courant con-stant</td><td>2</td><td>200</td><td>450</td><td>n/a</td><td>Arrêt roue libre</td><td>n/a</td><td>n/a</td></tr>
<tr><td>Convoyeur</td><td>Courant con-stant</td><td>5</td><td>200</td><td>450</td><td>n/a</td><td>Arrêt roue libre</td><td>n/a</td><td>n/a</td></tr>
<tr><td>Propulseur étrave</td><td>Courant con-stant</td><td>5</td><td>100</td><td>400</td><td>n/a</td><td>Arrêt roue libre</td><td>n/a</td><td>n/a</td></tr>
<tr><td>Scie à bande</td><td>Courant con-stant</td><td>2</td><td>200</td><td>450</td><td>n/a</td><td>Arrêt roue libre</td><td>n/a</td><td>n/a</td></tr>
</table>
</div>

## R E M A R Q U E

Les réglages du profil de démarrage et d’arrêt progressifs s’appliquent uniquement lors de l’utilisation du contrôle progressif. Les réglages sont ignorés pour tous les autres modes de démarrage et d’arrêt.

<span id="page-50"></span>

![](_img/p0050-03.png){width=68px}
