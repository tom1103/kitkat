# 6.21 Groupe de paramètres 21- Boucl.fermée ét.

## 6.21.1 Présentation du groupe de paramètres 21- Boucl.fermée ét.

Outre le contrôleur du PID interne, le VLT® HVAC Drive propose trois contrôleurs du PID en boucle fermée étendue. Ceux-ci peuvent être configurés indépendamment pour contrôler des actionneurs externes (vannes, registres, etc.) ou pour être utilisés conjointement au contrôleur du PID interne afin d’améliorer les réponses dynamiques aux modifications de consigne ou perturbations de charge.

Les contrôleurs du PID en boucle fermée étendue peuvent être interconnectés ou connectés au contrôleur du PID en boucle fermée interne afin de constituer une configuration à double boucle.

Pour commander un dispositif modulant, comme un moteur de vanne, ce dispositif doit être un servo-moteur de position pourvu de composants électroniques intégrés acceptant un signal de commande de 0 à 10 V provenant du VLT® Analog I/O Option MCB 109 ou un signal de commande de 0/4 à 20 mA provenant du VLT® General Purpose I/O MCB 101. Cette fonction de sortie peut être programmée aux paramètres suivants :

- Carte de commande, borne 42 : paramètre 6-50 S.born. (réglages [113] ... [115] ou [149] ... [151], Boucle fermée ét. 1/2/3)

- VLT® General Purpose I/O MCB 101, borne X30/8 : paramètre 6-60 Sortie borne X30/8 (réglages [113] ... [115] ou [149] ... [151], Boucle fermée ét. 1/2/3)

<span id="page-469"></span>

- VLT® Analog I/O Option MCB 109, borne X42/7 (réglages [113] à [115], Boucle fermée ét. 1/2/3)

VLT® General Purpose I/O MCB 101 et VLT® Analog I/O Option MCB 109 sont des cartes en option.

## 6.21.2 21-0* Réglage auto PID ét.

Les contrôleurs du PID en boucle fermée étendue peuvent faire l’objet d’un réglage automatique individuel, ce qui simplifie la mise en service et permet alors de gagner du temps tout en garantissant un réglage précis du contrôleur du PID.

Pour utiliser le réglage automatique PID, configurer le contrôleur du PID étendu concerné pour l’application.

Utiliser un LCP graphique afin de réagir aux messages pendant la séquence de réglage automatique.

Lorsque le réglage automatique est activé, le paramètre 21-09 Régl. auto PID place le contrôleur du PID impliqué en mode de réglage automatique PID. Le LCP affiche ensuite des instructions à l’écran. Le réglage automatique PID introduit des modifications progressives et surveille le signal de retour. Selon la réponse du signal de retour, les valeurs requises suivantes sont calculées :

- Gain proportionnel

   - ¢ Paramètre 21-21 Gain proportionnel ext 1 pour EXT CL 1.

   - ¢ Paramètre 21-41 Gain proportionnel ext 2 pour EXT CL 2.

   - ¢ Paramètre 21-61 Gain proportionnel ext 3 pour EXT CL 3.

- Temps d’intégration

   - ¢ Paramètre 21-22 Tps intégral ext. 1 pour EXT CL 1.

   - ¢ Paramètre 21-42 Tps intégral ext. 2 pour EXT CL 2.

   - ¢ Paramètre 21-62 Tps intégral ext. 3 pour EXT CL 3.

Le temps de dérivée du PID est réglé sur 0 dans les paramètres suivants :

- Paramètre 21-23 Temps de dérivée ext. 1 pour EXT CL 1.

- Paramètre 21-43 Temps de dérivée ext. 2 pour EXT CL 2.

- Paramètre 21-63 Temps de dérivée ext. 3 pour EXT CL 3.

- Paramètre 21-20 Contrôle normal/inverse ext 1 pour EXT CL 1.

- Paramètre 21-40 Contrôle normal/inverse ext 2 pour EXT CL 2.

- Paramètre 21-60 Contrôle normal/inverse ext 3 pour EXT CL 3.

Ces valeurs calculées sont affichées sur le LCP et peuvent être acceptées ou rejetées. Une fois acceptées, les valeurs sont écrites dans les paramètres concernés et le mode de réglage automatique PID est désactivé au paramètre 21-09 Régl. auto PID.

En fonction du système contrôlé, le réglage automatique PID peut prendre plusieurs minutes. Avant d’activer le réglage automatique PID, éliminer tout bruit excessif du capteur de signal de retour à l’aide du filtre d’entrée (voir _groupes de paramètres 5-5* Entrée impulsions_ , _6-** E/S ana._ et _26-** Option E/S ana. MCB 109_ , constante de temps de filtre de la borne 53/54 et constante de temps du filtre d’impulsions #29/33).

#### 21-00 Type boucle fermée

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Auto</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre définit la réponse de l’application. Le mode par défaut doit être suffisant pour répondre à la plupart des applications. Si la vitesse de l’application correspondante est connue, elle peut être sélectionnée dans ce paramètre. Cela diminue le temps nécessaire pour effectuer le réglage automatique PID.

<span id="page-470"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0*]</td><td>Auto</td><td></td></tr>
<tr><td>[1]</td><td>Pression rapide</td><td></td></tr>
<tr><td>[2]</td><td>Pression lente</td><td></td></tr>
<tr><td>[3]</td><td>Température rapide</td><td></td></tr>
<tr><td>[4]</td><td>Température lente</td><td></td></tr>
</table>
</div>

#### 21-01 Mode réglage

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Normal</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0*]</td><td>Normal</td><td>Le réglage Normal de ce paramètre convient pour le contrôle de la pression dans les systèmes de ventilateur.</td></tr>
<tr><td>[1]</td><td>Rapide</td><td>Le réglage Rapide est généralement utilisé dans les systèmes de pompage où une réponse de contrôle plus rapide est requise.</td></tr>
</table>
</div>

#### 21-02 Modif. sortie PID

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0,10</td><td>Type de paramètre :</td><td>Plage, 0,01 à 0,50</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre règle l’amplitude du changement de pas lors du réglage automatique. La valeur correspond à un pourcentage de la plage de fonctionnement maximale. En d’autres termes, si la tension de sortie analogique maximale est réglée sur 10 V, 0,10 correspond à 10 % de 10 V, soit 1 V. Régler ce paramètre sur une valeur entraînant des modifications de signal de retour comprises entre 10 et 20 % afin d’obtenir le réglage le plus précis possible.

#### 21-03 Niveau de retour min.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>-999999,999</td><td>Type de paramètre :</td><td>Plage, -999999,999 à par. 21-04</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir le niveau de signal de retour minimum admissible en unités utilisateur, tel que défini aux :

- Paramètre 21-10 Unité réf/retour ext. 1 pour EXT CL 1.

- Paramètre 21-30 Unité réf/retour ext. 2 pour EXT CL 2.

- Paramètre 21-50 Unité Unité réf/retour ext. EXT CL.

Si le niveau descend en dessous du paramètre 21-03 Niveau de retour min., le réglage automatique PID est interrompu et un message d’erreur s’affiche sur l’écran.

<span id="page-471"></span>

#### 21-04 Niveau de retour max.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>999999,999</td><td>Type de paramètre :</td><td>Plage, par. 21-03 à 999999,999</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir le niveau de signal de retour maximum admissible en unités utilisateur, tel que défini aux :

- Paramètre 21-10 Unité réf/retour ext. 1 pour EXT CL 1.

- Paramètre 21-30 Unité réf/retour ext. 2 pour EXT CL 2.

- Paramètre 21-50 Unité Unité réf/retour ext. EXT CL.

Si le niveau dépasse la valeur du paramètre 21-04 Niveau de retour max., le réglage automatique PID est interrompu et un message d’erreur s’affiche sur l’écran.

#### 21-09 Régl. auto PID

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Désactivé</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre permet de régler automatiquement la sélection du contrôleur du PID étendu et démarre le réglage automatique PID pour ce contrôleur. Une fois le réglage automatique effectué et les paramètres acceptés ou rejetés en appuyant sur [OK] ou [Cancel] à la fin du réglage, ce paramètre est réinitialisé sur [0] Désactivé.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0*]</td><td>Désactivé</td><td></td></tr>
<tr><td>[1]</td><td>PID étendu 1 activé</td><td></td></tr>
<tr><td>[2]</td><td>PID étendu 2 activé</td><td></td></tr>
<tr><td>[3]</td><td>PID étendu 3 activé</td><td></td></tr>
</table>
</div>

<span id="page-472"></span>

## 6.21.3 21-1* Réf/ret PID ét. 1

![](../_img/p0472-02.png){width=682px}

**Illustration 81: Réf/ret PID ét. 1**

#### 21-10 Unité réf/retour ext. 1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[1] %</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner l’unité souhaitée pour la référence et le signal de retour.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Aucun</td><td></td></tr>
<tr><td>[1]*</td><td>%</td><td></td></tr>
<tr><td>[5]</td><td>PPM</td><td></td></tr>
<tr><td>[10]</td><td>1/min</td><td></td></tr>
<tr><td>[11]</td><td>tr/min</td><td></td></tr>
<tr><td>[12]</td><td>Imp/s</td><td></td></tr>
<tr><td>[20]</td><td>l/s</td><td></td></tr>
<tr><td>[21]</td><td>l/min</td><td></td></tr>
<tr><td>[22]</td><td>l/h</td><td></td></tr>
<tr><td>[23]</td><td>m<sup>3</sup>/s</td><td></td></tr>
<tr><td>[24]</td><td>m<sup>3</sup>/min</td><td></td></tr>
<tr><td>[25]</td><td>m<sup>3</sup>/h</td><td></td></tr>
<tr><td>[30]</td><td>kg/s</td><td></td></tr>
<tr><td>[31]</td><td>kg/min</td><td></td></tr>
<tr><td>[32]</td><td>kg/h</td><td></td></tr>
<tr><td>[33]</td><td>t/min</td><td></td></tr>
</table>
</div>

<span id="page-473"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[34]</td><td>t/h</td><td></td></tr>
<tr><td>[40]</td><td>m/s</td><td></td></tr>
<tr><td>[41]</td><td>m/min</td><td></td></tr>
<tr><td>[45]</td><td>m</td><td></td></tr>
<tr><td>[60]</td><td>°C</td><td></td></tr>
<tr><td>[70]</td><td>mbar</td><td></td></tr>
<tr><td>[71]</td><td>bar</td><td></td></tr>
<tr><td>[72]</td><td>Pa</td><td></td></tr>
<tr><td>[73]</td><td>kPa</td><td></td></tr>
<tr><td>[74]</td><td>m WG</td><td></td></tr>
<tr><td>[75]</td><td>mm Hg</td><td></td></tr>
<tr><td>[80]</td><td>kW</td><td></td></tr>
<tr><td>[120]</td><td>GPM</td><td></td></tr>
<tr><td>[121]</td><td>gal/s</td><td></td></tr>
<tr><td>[122]</td><td>gal/min</td><td></td></tr>
<tr><td>[123]</td><td>gal/h</td><td></td></tr>
<tr><td>[124]</td><td>CFM</td><td></td></tr>
<tr><td>[125]</td><td>ft<sup>3</sup>/s</td><td></td></tr>
<tr><td>[126]</td><td>ft<sup>3</sup>/min</td><td></td></tr>
<tr><td>[127]</td><td>ft<sup>3</sup>/h</td><td></td></tr>
<tr><td>[130]</td><td>lb/s</td><td></td></tr>
<tr><td>[131]</td><td>lb/min</td><td></td></tr>
<tr><td>[132]</td><td>lb/h</td><td></td></tr>
<tr><td>[140]</td><td>pi/s</td><td></td></tr>
<tr><td>[141]</td><td>pi/min</td><td></td></tr>
<tr><td>[145]</td><td>pi</td><td></td></tr>
<tr><td>[160]</td><td>°F</td><td></td></tr>
<tr><td>[170]</td><td>psi</td><td></td></tr>
<tr><td>[171]</td><td>lb/po<sup>2</sup></td><td></td></tr>
<tr><td>[172]</td><td>po WG</td><td></td></tr>
<tr><td>[173]</td><td>pi WG</td><td></td></tr>
<tr><td>[174]</td><td>po Hg</td><td></td></tr>
<tr><td>[180]</td><td>CV</td><td></td></tr>
</table>
</div>

21-11 Référence min. ext. 1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 ExtPID1Unit</td><td>Type de paramètre :</td><td>Plage, -999999,999 à par. 21-12 Ext.PID1Unit</td></tr>
</table>
</div>

<span id="page-474"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner la référence minimale du contrôleur de boucle fermée 1.

#### 21-12 Référence max. ext.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>100 ExtPID1Unit</td><td>Type de paramètre :</td><td>Plage, par. 21-11 à 999999,999 Ext.PID1Unit</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Définir la valeur du paramètre 21-12 Référence max. ext. 1 avant de régler les valeurs pour le contrôleur du PID au _groupe de paramètres 20-9* Contrôleur PID_ .

Sélectionner la référence maximale pour le contrôleur de boucle fermée 1. La dynamique du contrôleur du PID dépend de la valeur définie dans ce paramètre. Voir aussi le paramètre 21-21 Gain proportionnel ext 1.

#### 21-13 Source référence ext. 1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Pas de fonction</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Si le signal de retour n’est pas utilisé, régler sa source sur [0] Pas de fonction. Le paramètre 20-20 Fonction de retour détermine comment le contrôleur du PID utilise les 3 retours possibles.

Ce paramètre définit l’entrée du variateur à traiter comme la source du signal de référence du contrôleur de boucle fermée 1. Les entrées analogiques X30/11 et X30/12 font référence aux entrées du VLT® General Purpose I/O Card MCB 101.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Pas de fonction</td><td>Utiliser cette sélection si le retour n’est pas utilisé.</td></tr>
<tr><td>[1]</td><td>Entrée ANA 53</td><td></td></tr>
<tr><td>[2]</td><td>Entrée ANA 54</td><td></td></tr>
<tr><td>[7]</td><td>Entrée ANA X30/11</td><td></td></tr>
<tr><td>[8]</td><td>Entrée ANA X30/12</td><td></td></tr>
<tr><td>[11]</td><td>Référence bus locale</td><td></td></tr>
<tr><td>[20]</td><td>Potentiomètre digital</td><td></td></tr>
<tr><td>[21]</td><td>Entrée ANA X30/11</td><td></td></tr>
<tr><td>[22]</td><td>Entrée ANA X30/12</td><td></td></tr>
</table>
</div>

![](../_img/p0474-14.png){width=701px}

<span id="page-475"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[23]</td><td>Entrée ANA X42/1</td><td></td></tr>
<tr><td>[24]</td><td>Entrée ANA X42/3</td><td></td></tr>
<tr><td>[25]</td><td>Entrée ANA X42/5</td><td></td></tr>
<tr><td>[29]</td><td>Entrée ANA X48/2</td><td></td></tr>
<tr><td>[30]</td><td>Boucle fermée ét. 1</td><td></td></tr>
<tr><td>[31]</td><td>Boucle fermée ét. 2</td><td></td></tr>
<tr><td>[32]</td><td>Boucle fermée ét. 3</td><td></td></tr>
<tr><td>[35]</td><td>Digital input select</td><td></td></tr>
<tr><td>[37]</td><td>Entrée ANA X49/1</td><td></td></tr>
<tr><td>[38]</td><td>Entrée ANA X49/3</td><td></td></tr>
<tr><td>[39]</td><td>Entrée ANA X49/5</td><td></td></tr>
<tr><td>[133]</td><td>Fieldbus REF 1</td><td></td></tr>
</table>
</div>

#### 21-14 Source retour ext. 1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Pas de fonction</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre définit l’entrée du variateur à traiter comme la source du signal de retour du contrôleur de boucle fermée 1. Les entrées analogiques X30/11 et X30/12 font référence aux entrées du VLT® General Purpose I/O Card MCB 101.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Pas de fonction</td><td></td></tr>
<tr><td>[1]</td><td>Entrée ANA 53</td><td></td></tr>
<tr><td>[2]</td><td>Entrée ANA 54</td><td></td></tr>
<tr><td>[3]</td><td>Entrée impulsions 29</td><td></td></tr>
<tr><td>[4]</td><td>Entrée impulsions 33</td><td></td></tr>
<tr><td>[7]</td><td>Entrée ANA X30/11</td><td></td></tr>
<tr><td>[8]</td><td>Entrée ANA X30/12</td><td></td></tr>
<tr><td>[9]</td><td>Entrée ANA X42/1</td><td></td></tr>
<tr><td>[10]</td><td>Entrée ANA X42/3</td><td></td></tr>
<tr><td>[11]</td><td>Entrée ANA X42/5</td><td></td></tr>
<tr><td>[15]</td><td>Entrée ANA X48/2</td><td></td></tr>
<tr><td>[16]</td><td>Entrée ANA X49/1</td><td></td></tr>
<tr><td>[17]</td><td>Entrée ANA X49/3</td><td></td></tr>
<tr><td>[18]</td><td>Entrée ANA X49/5</td><td></td></tr>
<tr><td>[19]</td><td>Pressure 3</td><td></td></tr>
<tr><td>[20]</td><td>Pressure 4</td><td></td></tr>
</table>
</div>

<span id="page-476"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[21]</td><td>Pressure 1</td><td></td></tr>
<tr><td>[22]</td><td>Pressure 2</td><td></td></tr>
<tr><td>[99]</td><td>Normal feedback</td><td></td></tr>
<tr><td>[100]</td><td>Retour du bus 1</td><td></td></tr>
<tr><td>[101]</td><td>Retour du bus 2</td><td></td></tr>
<tr><td>[102]</td><td>Retour bus 3</td><td></td></tr>
<tr><td>[104]</td><td>Sensorless flow</td><td>Nécessite une configuration à l’aide du VLT® Motion Control Tool MCT 10 avec module sans capteur.</td></tr>
<tr><td>[105]</td><td>Sensorless pressure</td><td>Nécessite une configuration à l’aide du VLT® Motion Control Tool MCT 10 avec module sans capteur.</td></tr>
<tr><td>[110]</td><td>Air pres. to flow</td><td></td></tr>
</table>
</div>

#### 21-15 Consigne ext. 1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 ExtPID1Unit</td><td>Type de paramètre :</td><td>Plage, -999999,999 à 999999,999 Ext.PID1Unit</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

La référence de consigne est utilisée dans la boucle fermée étendue 1. La valeur Consigne ext. 1 est ajoutée à la valeur Source référence ext. 1 sélectionnée au paramètre 21-13 Source référence ext. 1.

#### 21-17 Réf. Réf. [unité]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 ExtPID1Unit</td><td>Type de paramètre :</td><td>Plage, -999999,999 à 999999,999 Ext.PID1Unit</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Affichage de la valeur de référence du contrôleur de boucle fermée 1.

#### 21-18 Retour ext. 1 [unité]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 ExtPID1Unit</td><td>Type de paramètre :</td><td>Plage, -999999,999 à 999999,999 Ext.PID1Unit</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Affichage de la valeur du signal de retour du contrôleur de boucle fermée 1.

#### 21-19 Sortie ext. 1 [%]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 %</td><td>Type de paramètre :</td><td>Plage, 0 à 100 %</td></tr>
</table>
</div>

<span id="page-477"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Affichage de la valeur de sortie du contrôleur de boucle fermée 1.

## 6.21.4 21-2* PID étendu 1

21-20 Contrôle normal/inverse ext 1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Normal</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0*]</td><td>Normal</td><td>Réduit la sortie lorsque le signal de retour est supérieur à la référence.</td></tr>
<tr><td>[1]</td><td>Inverse</td><td>Augmente la sortie lorsque le signal de retour est supérieur à la référence.</td></tr>
</table>
</div>

#### 21-21 Gain proportionnel ext 1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0,01</td><td>Type de paramètre :</td><td>Plage, 0=Inactif à 10</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Le gain proportionnel indique le facteur d’amplification de l’erreur entre le signal de retour et la consigne. Si (erreur x gain) se déclenche avec une valeur égale à celle définie dans le paramètre 20-14 Réf./retour maximum, le contrôleur du PID essaie de modifier la fréquence de sortie égale à celle définie dans le paramètre 4-13 Vit.mot., limite supér. [tr/min]/paramètre 4-14 Vitesse moteur limite haute [Hz]. La fréquence de sortie est toutefois limitée par ce réglage.

Calculer l’intervalle proportionnel (erreur entraînant une variation en sortie dans une plage de 0 à 100 %) à l’aide de cette formule :

![](../_img/p0477-10.png){width=196px}

21-22 Tps intégral ext. 1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>10000 s</td><td>Type de paramètre :</td><td>0,01-10000=Off s</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Au fur et à mesure, l’intégrateur accumule un gain à la sortie du contrôleur du PID tant qu’il y a un écart entre la référence/la consigne et les signaux de retour. Le gain est proportionnel à l’ampleur de l’écart. Cela garantit que l’écart (erreur) est proche de zéro. Si le temps d’intégration est réglé sur une valeur faible, le système réagit rapidement à tout écart. Une valeur trop faible risque toutefois d’affecter la stabilité de contrôle. La valeur définie correspond au temps nécessaire à l’intégrateur pour ajouter un gain égal à la valeur

<span id="page-478"></span>

proportionnelle d’un écart donné. Si la valeur est réglée sur 10000, le contrôleur agit comme un contrôleur proportionnel pur avec une bande P fondée sur la valeur définie au paramètre 20-93 Gain proportionnel PID. En l’absence d’écart, la sortie du contrôleur proportionnel est égale à 0.

#### 21-23 Temps de dérivée ext. 1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 s</td><td>Type de paramètre :</td><td>Plage, 0=Inactif à 10 s</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Le différenciateur ne réagit pas à une erreur constante. Il apporte un gain uniquement lorsque le signal de retour change. Plus le signal de retour change rapidement, plus le gain du différentiateur est important.

#### 21-24 Limit.gain.D ext 1 gain diff.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>5</td><td>Type de paramètre :</td><td>Plage, 1 à 50</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-1</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Régler la limite pour le gain différentiel (GD). Le GD augmente en cas de changements rapides. Limiter le GD pour obtenir un gain différentiel réel aux changements lents et un gain différentiel constant aux changements rapides.

#### 21-26 Ext. 1 On Reference Bandwidth

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>5 %</td><td>Type de paramètre :</td><td>Plage, 0 à 200 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la largeur de bande sur référence. Lorsque l’erreur du régulateur PID (différence entre la référence et le retour) est inférieure à la valeur de ce paramètre, le bit d’état Sur réf. est haut.

## 6.21.5 21-3* Réf/ret PID ét. 2.

#### 21-30 Unité réf/retour ext. 2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[1] %</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner l’unité souhaitée pour la référence et le signal de retour.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Aucun</td><td></td></tr>
<tr><td>[1]*</td><td>%</td><td></td></tr>
<tr><td>[5]</td><td>PPM</td><td></td></tr>
</table>
</div>

![](../_img/p0478-16.png){width=701px}

<span id="page-479"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[10]</td><td>1/min</td><td></td></tr>
<tr><td>[11]</td><td>tr/min</td><td></td></tr>
<tr><td>[12]</td><td>Imp/s</td><td></td></tr>
<tr><td>[20]</td><td>l/s</td><td></td></tr>
<tr><td>[21]</td><td>l/min</td><td></td></tr>
<tr><td>[22]</td><td>l/h</td><td></td></tr>
<tr><td>[23]</td><td>m<sup>3</sup>/s</td><td></td></tr>
<tr><td>[24]</td><td>m<sup>3</sup>/min</td><td></td></tr>
<tr><td>[25]</td><td>m<sup>3</sup>/h</td><td></td></tr>
<tr><td>[30]</td><td>kg/s</td><td></td></tr>
<tr><td>[31]</td><td>kg/min</td><td></td></tr>
<tr><td>[32]</td><td>kg/h</td><td></td></tr>
<tr><td>[33]</td><td>t/min</td><td></td></tr>
<tr><td>[34]</td><td>t/h</td><td></td></tr>
<tr><td>[40]</td><td>m/s</td><td></td></tr>
<tr><td>[41]</td><td>m/min</td><td></td></tr>
<tr><td>[45]</td><td>m</td><td></td></tr>
<tr><td>[60]</td><td>°C</td><td></td></tr>
<tr><td>[70]</td><td>mbar</td><td></td></tr>
<tr><td>[71]</td><td>bar</td><td></td></tr>
<tr><td>[72]</td><td>Pa</td><td></td></tr>
<tr><td>[73]</td><td>kPa</td><td></td></tr>
<tr><td>[74]</td><td>m WG</td><td></td></tr>
<tr><td>[75]</td><td>mm Hg</td><td></td></tr>
<tr><td>[80]</td><td>kW</td><td></td></tr>
<tr><td>[120]</td><td>GPM</td><td></td></tr>
<tr><td>[121]</td><td>gal/s</td><td></td></tr>
<tr><td>[122]</td><td>gal/min</td><td></td></tr>
<tr><td>[123]</td><td>gal/h</td><td></td></tr>
<tr><td>[124]</td><td>CFM</td><td></td></tr>
<tr><td>[125]</td><td>ft<sup>3</sup>/s</td><td></td></tr>
<tr><td>[126]</td><td>ft<sup>3</sup>/min</td><td></td></tr>
<tr><td>[127]</td><td>ft<sup>3</sup>/h</td><td></td></tr>
<tr><td>[130]</td><td>lb/s</td><td></td></tr>
<tr><td>[131]</td><td>lb/min</td><td></td></tr>
<tr><td>[132]</td><td>lb/h</td><td></td></tr>
</table>
</div>

![](../_img/p0479-02.png){width=720px}

<span id="page-480"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[140]</td><td>pi/s</td><td></td></tr>
<tr><td>[141]</td><td>pi/min</td><td></td></tr>
<tr><td>[145]</td><td>pi</td><td></td></tr>
<tr><td>[160]</td><td>°F</td><td></td></tr>
<tr><td>[170]</td><td>psi</td><td></td></tr>
<tr><td>[171]</td><td>lb/po<sup>2</sup></td><td></td></tr>
<tr><td>[172]</td><td>po WG</td><td></td></tr>
<tr><td>[173]</td><td>pi WG</td><td></td></tr>
<tr><td>[174]</td><td>po Hg</td><td></td></tr>
<tr><td>[180]</td><td>CV</td><td></td></tr>
</table>
</div>

#### 21-31 Référence min. ext. 2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 ExtPID2Unit</td><td>Type de paramètre :</td><td>Plage, -999999,999 à par. 21-32 Ext.PID2Unit</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner la référence minimale du contrôleur de boucle fermée 2.

#### 21-32 Référence max. ext. 2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>100 ExtPID2Unit</td><td>Type de paramètre :</td><td>Plage, par. 21-31 à 999999,999 Ext.PID1Unit</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Définir la valeur du paramètre 21-32 Référence max. ext. 2 avant de régler les valeurs pour le contrôleur du PID au _groupe de paramètres 20-9* Contrôleur PID_ .

Sélectionner la référence maximale pour le contrôleur de boucle fermée 1. La dynamique du contrôleur du PID dépend de la valeur définie dans ce paramètre. Voir aussi le paramètre 21-41 Gain proportionnel ext 2.

#### 21-33 Source référence ext. 2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Pas de fonction</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<span id="page-481"></span>

**REMARQUE**

Si le signal de retour n’est pas utilisé, régler sa source sur [0] Pas de fonction. Le paramètre 20-20 Fonction de retour détermine comment le contrôleur du PID utilise les 3 retours possibles.

Ce paramètre définit l’entrée du variateur à traiter comme la source du signal de référence du contrôleur de boucle fermée 2. Les entrées analogiques X30/11 et X30/12 font référence aux entrées du VLT® General Purpose I/O Card MCB 101.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Pas de fonction</td><td>Utiliser cette sélection si le retour n’est pas utilisé.</td></tr>
<tr><td>[1]</td><td>Entrée ANA 53</td><td></td></tr>
<tr><td>[2]</td><td>Entrée ANA 54</td><td></td></tr>
<tr><td>[7]</td><td>Entrée ANA X30/11</td><td></td></tr>
<tr><td>[8]</td><td>Entrée ANA X30/12</td><td></td></tr>
<tr><td>[11]</td><td>Référence bus locale</td><td></td></tr>
<tr><td>[20]</td><td>Potentiomètre digital</td><td></td></tr>
<tr><td>[21]</td><td>Entrée ANA X30/11</td><td></td></tr>
<tr><td>[22]</td><td>Entrée ANA X30/12</td><td></td></tr>
<tr><td>[23]</td><td>Entrée ANA X42/1</td><td></td></tr>
<tr><td>[24]</td><td>Entrée ANA X42/3</td><td></td></tr>
<tr><td>[25]</td><td>Entrée ANA X42/5</td><td></td></tr>
<tr><td>[29]</td><td>Entrée ANA X48/2</td><td></td></tr>
<tr><td>[30]</td><td>Boucle fermée ét. 1</td><td></td></tr>
<tr><td>[31]</td><td>Boucle fermée ét. 2</td><td></td></tr>
<tr><td>[32]</td><td>Boucle fermée ét. 3</td><td></td></tr>
<tr><td>[37]</td><td>Entrée ANA X49/1</td><td></td></tr>
<tr><td>[38]</td><td>Entrée ANA X49/3</td><td></td></tr>
<tr><td>[39]</td><td>Entrée ANA X49/5</td><td></td></tr>
<tr><td>[133]</td><td>Fieldbus REF 1</td><td></td></tr>
</table>
</div>

#### 21-34 Source retour ext. 2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Pas de fonction</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre définit l’entrée du variateur à traiter comme la source du signal de retour du contrôleur de boucle fermée 2. Les entrées analogiques X30/11 et X30/12 font référence aux entrées du VLT® General Purpose I/O Card MCB 101.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Pas de fonction</td><td></td></tr>
<tr><td>[1]</td><td>Entrée ANA 53</td><td></td></tr>
</table>
</div>

![](../_img/p0481-09.png){width=720px}

<span id="page-482"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[2]</td><td>Entrée ANA 54</td><td></td></tr>
<tr><td>[3]</td><td>Entrée impulsions 29</td><td></td></tr>
<tr><td>[4]</td><td>Entrée impulsions 33</td><td></td></tr>
<tr><td>[7]</td><td>Entrée ANA X30/11</td><td></td></tr>
<tr><td>[8]</td><td>Entrée ANA X30/12</td><td></td></tr>
<tr><td>[9]</td><td>Entrée ANA X42/1</td><td></td></tr>
<tr><td>[10]</td><td>Entrée ANA X42/3</td><td></td></tr>
<tr><td>[11]</td><td>Entrée ANA X42/5</td><td></td></tr>
<tr><td>[15]</td><td>Entrée ANA X48/2</td><td></td></tr>
<tr><td>[16]</td><td>Entrée ANA X49/1</td><td></td></tr>
<tr><td>[17]</td><td>Entrée ANA X49/3</td><td></td></tr>
<tr><td>[18]</td><td>Entrée ANA X49/5</td><td></td></tr>
<tr><td>[19]</td><td>Pressure 3</td><td></td></tr>
<tr><td>[20]</td><td>Pressure 4</td><td></td></tr>
<tr><td>[21]</td><td>Pressure 1</td><td></td></tr>
<tr><td>[22]</td><td>Pressure 2</td><td></td></tr>
<tr><td>[99]</td><td>Normal feedback</td><td></td></tr>
<tr><td>[100]</td><td>Retour du bus 1</td><td></td></tr>
<tr><td>[101]</td><td>Retour du bus 2</td><td></td></tr>
<tr><td>[102]</td><td>Retour bus 3</td><td></td></tr>
<tr><td>[104]</td><td>Sensorless flow</td><td>Nécessite une configuration à l’aide du VLT® Motion Control Tool MCT 10 avec module sans capteur.</td></tr>
<tr><td>[105]</td><td>Sensorless pressure</td><td>Nécessite une configuration à l’aide du VLT® Motion Control Tool MCT 10 avec module sans capteur.</td></tr>
<tr><td>[110]</td><td>Air pres. to flow</td><td></td></tr>
</table>
</div>

#### 21-35 Consigne ext. 2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 ExtPID2Unit</td><td>Type de paramètre :</td><td>Plage, -999999,999 à 999999,999 Ext.PID1Unit</td></tr>
<tr><td>Consigne :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

La référence de consigne est utilisée dans la boucle fermée étendue 2. La valeur Consigne ext. 1 est ajoutée à la valeur Source référence ext. 1 sélectionnée au paramètre 21-33 Source référence ext. 2.

#### 21-37 Réf. ext. 2 [unité]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 ExtPID2Unit</td><td>Type de paramètre :</td><td>Plage, -999999,999 à 999999,999 Ext.PID2Unit</td></tr>
</table>
</div>

![](../_img/p0482-07.png){width=701px}

<span id="page-483"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Affichage de la valeur de référence du contrôleur de boucle fermée 2.

21-38 Retour ext. 2 [unité]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 ExtPID2Unit</td><td>Type de paramètre :</td><td>Plage, -999999,999 à 999999,999 Ext.PID1Unit</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Affichage de la valeur du signal de retour du contrôleur de boucle fermée 2.

#### 21-39 Sortie ext. 2 [%]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 %</td><td>Type de paramètre :</td><td>Plage, 0 à 100 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Affichage de la valeur de sortie du contrôleur de boucle fermée 2.

## 6.21.6 21-4* PID étendu 2

21-40 Contrôle normal/inverse ext 2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Normal</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0*]</td><td>Normal</td><td>Réduit la sortie lorsque le signal de retour est supérieur à la référence.</td></tr>
<tr><td>[1]</td><td>Inverse</td><td>Augmente la sortie lorsque le signal de retour est supérieur à la référence.</td></tr>
</table>
</div>

21-41 Gain proportionnel ext 2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0,01</td><td>Type de paramètre :</td><td>Plage, 0=Inactif à 10</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<span id="page-484"></span>

Le gain proportionnel indique le facteur d’amplification de l’erreur entre le signal de retour et la consigne. Si (erreur x gain) se déclenche avec une valeur égale à celle définie dans le paramètre 20-14 Réf./retour maximum, le contrôleur du PID essaie de modifier la fréquence de sortie égale à celle définie dans le paramètre 4-13 Vit.mot., limite supér. [tr/min]/paramètre 4-14 Vitesse moteur limite haute [Hz]. La fréquence de sortie est toutefois limitée par ce réglage.

Calculer l’intervalle proportionnel (erreur entraînant une variation en sortie dans une plage de 0 à 100 %) à l’aide de cette formule :

![](../_img/p0484-03.png){width=196px}

21-42 Tps intégral ext. 2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>10000 s</td><td>Type de paramètre :</td><td>0,01-10000=Off s</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Au fur et à mesure, l’intégrateur accumule un gain à la sortie du contrôleur du PID tant qu’il y a un écart entre la référence/la consigne et les signaux de retour. Le gain est proportionnel à l’ampleur de l’écart. Cela garantit que l’écart (erreur) est proche de zéro. Si le temps d’intégration est réglé sur une valeur faible, le système réagit rapidement à tout écart. Une valeur trop faible risque toutefois d’affecter la stabilité de contrôle. La valeur définie correspond au temps nécessaire à l’intégrateur pour ajouter un gain égal à la valeur proportionnelle d’un écart donné. Si la valeur est réglée sur 10000, le contrôleur agit comme un contrôleur proportionnel pur avec une bande P fondée sur la valeur définie au paramètre 20-93 Gain proportionnel PID. En l’absence d’écart, la sortie du contrôleur proportionnel est égale à 0.

#### 21-43 Temps de dérivée ext. 2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 s</td><td>Type de paramètre :</td><td>Plage, 0=Inactif à 10 s</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Le différenciateur ne réagit pas à une erreur constante. Il apporte un gain uniquement lorsque le signal de retour change. Plus le signal de retour change rapidement, plus le gain du différentiateur est important.

#### 21-44 Limit.gain.D ext. 2 gain diff.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>5</td><td>Type de paramètre :</td><td>Plage, 1 à 50</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-1</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Régler la limite pour le gain différentiel (GD). Le GD augmente en cas de changements rapides. Limiter le GD pour obtenir un gain différentiel réel aux changements lents et un gain différentiel constant aux changements rapides.

#### 21-46 Ext. 2 On Reference Bandwidth

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>5 %</td><td>Type de paramètre :</td><td>Plage, 0 à 200 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

![](../_img/p0484-15.png){width=701px}

<span id="page-485"></span>

Saisir la largeur de bande sur référence. Lorsque l’erreur du régulateur PID (différence entre la référence et le retour) est inférieure à la valeur de ce paramètre, le bit d’état Sur réf. est haut.

## 6.21.7 21-5* Réf/ret PID ét. 3.

21-50 Unité réf/retour ext. 3

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[1] %</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner l’unité souhaitée pour la référence et le signal de retour.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Aucun</td><td></td></tr>
<tr><td>[1]*</td><td>%</td><td></td></tr>
<tr><td>[5]</td><td>PPM</td><td></td></tr>
<tr><td>[10]</td><td>1/min</td><td></td></tr>
<tr><td>[11]</td><td>tr/min</td><td></td></tr>
<tr><td>[12]</td><td>Imp/s</td><td></td></tr>
<tr><td>[20]</td><td>l/s</td><td></td></tr>
<tr><td>[21]</td><td>l/min</td><td></td></tr>
<tr><td>[22]</td><td>l/h</td><td></td></tr>
<tr><td>[23]</td><td>m<sup>3</sup>/s</td><td></td></tr>
<tr><td>[24]</td><td>m<sup>3</sup>/min</td><td></td></tr>
<tr><td>[25]</td><td>m<sup>3</sup>/h</td><td></td></tr>
<tr><td>[30]</td><td>kg/s</td><td></td></tr>
<tr><td>[31]</td><td>kg/min</td><td></td></tr>
<tr><td>[32]</td><td>kg/h</td><td></td></tr>
<tr><td>[33]</td><td>t/min</td><td></td></tr>
<tr><td>[34]</td><td>t/h</td><td></td></tr>
<tr><td>[40]</td><td>m/s</td><td></td></tr>
<tr><td>[41]</td><td>m/min</td><td></td></tr>
<tr><td>[45]</td><td>m</td><td></td></tr>
<tr><td>[60]</td><td>°C</td><td></td></tr>
<tr><td>[70]</td><td>mbar</td><td></td></tr>
<tr><td>[71]</td><td>bar</td><td></td></tr>
<tr><td>[72]</td><td>Pa</td><td></td></tr>
<tr><td>[73]</td><td>kPa</td><td></td></tr>
<tr><td>[74]</td><td>m WG</td><td></td></tr>
</table>
</div>

![](../_img/p0485-07.png){width=720px}

<span id="page-486"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[75]</td><td>mm Hg</td><td></td></tr>
<tr><td>[80]</td><td>kW</td><td></td></tr>
<tr><td>[120]</td><td>GPM</td><td></td></tr>
<tr><td>[121]</td><td>gal/s</td><td></td></tr>
<tr><td>[122]</td><td>gal/min</td><td></td></tr>
<tr><td>[123]</td><td>gal/h</td><td></td></tr>
<tr><td>[124]</td><td>CFM</td><td></td></tr>
<tr><td>[125]</td><td>ft<sup>3</sup>/s</td><td></td></tr>
<tr><td>[126]</td><td>ft<sup>3</sup>/min</td><td></td></tr>
<tr><td>[127]</td><td>ft<sup>3</sup>/h</td><td></td></tr>
<tr><td>[130]</td><td>lb/s</td><td></td></tr>
<tr><td>[131]</td><td>lb/min</td><td></td></tr>
<tr><td>[132]</td><td>lb/h</td><td></td></tr>
<tr><td>[140]</td><td>pi/s</td><td></td></tr>
<tr><td>[141]</td><td>pi/min</td><td></td></tr>
<tr><td>[145]</td><td>pi</td><td></td></tr>
<tr><td>[160]</td><td>°F</td><td></td></tr>
<tr><td>[170]</td><td>psi</td><td></td></tr>
<tr><td>[171]</td><td>lb/po<sup>2</sup></td><td></td></tr>
<tr><td>[172]</td><td>po WG</td><td></td></tr>
<tr><td>[173]</td><td>pi WG</td><td></td></tr>
<tr><td>[174]</td><td>po Hg</td><td></td></tr>
<tr><td>[180]</td><td>CV</td><td></td></tr>
</table>
</div>

#### 21-51 Référence min. ext. 3

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 ExtPID3Unit</td><td>Type de paramètre :</td><td>Plage, -999999,999 à par. 21-52 Ext.PID3Unit</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner la référence minimale pour le contrôleur de boucle fermée 3.

#### 21-52 Référence max. ext. 3

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>100 ExtPID3Unit</td><td>Type de paramètre :</td><td>Plage, par. 21-51 à 999999,999 Ext.PID3Unit</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
</table>
</div>

<span id="page-487"></span>

Type de données : Int32 Changement pendant Vrai l’exploitation :

**REMARQUE**

Définir la valeur du paramètre 21-52 Référence max. ext. 3 avant de régler les valeurs pour le contrôleur du PID au _groupe de paramètres 20-9* Contrôleur PID_ .

Sélectionner la référence maximale pour le contrôleur de boucle fermée 3. La dynamique du contrôleur du PID dépend de la valeur définie dans ce paramètre. Voir aussi le paramètre 21-61 Gain proportionnel ext 3.

#### 21-53 Source référence ext. 3

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Pas de fonction</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Si le signal de retour n’est pas utilisé, régler sa source sur [0] Pas de fonction. Le paramètre 20-20 Fonction de retour détermine comment le contrôleur du PID utilise les 3 retours possibles.

Ce paramètre définit l’entrée du variateur à traiter comme la source du signal de référence du contrôleur de boucle fermée 3. Les entrées analogiques X30/11 et X30/12 font référence aux entrées du VLT® General Purpose I/O Card MCB 101.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Pas de fonction</td><td>Utiliser cette sélection si le retour n’est pas utilisé.</td></tr>
<tr><td>[1]</td><td>Entrée ANA 53</td><td></td></tr>
<tr><td>[2]</td><td>Entrée ANA 54</td><td></td></tr>
<tr><td>[7]</td><td>Entrée ANA X30/11</td><td></td></tr>
<tr><td>[8]</td><td>Entrée ANA X30/12</td><td></td></tr>
<tr><td>[11]</td><td>Référence bus locale</td><td></td></tr>
<tr><td>[20]</td><td>Potentiomètre digital</td><td></td></tr>
<tr><td>[21]</td><td>Entrée ANA X30/11</td><td></td></tr>
<tr><td>[22]</td><td>Entrée ANA X30/12</td><td></td></tr>
<tr><td>[23]</td><td>Entrée ANA X42/1</td><td></td></tr>
<tr><td>[24]</td><td>Entrée ANA X42/3</td><td></td></tr>
<tr><td>[25]</td><td>Entrée ANA X42/5</td><td></td></tr>
<tr><td>[29]</td><td>Entrée ANA X48/2</td><td></td></tr>
<tr><td>[30]</td><td>Boucle fermée ét. 1</td><td></td></tr>
<tr><td>[31]</td><td>Boucle fermée ét. 2</td><td></td></tr>
<tr><td>[32]</td><td>Boucle fermée ét. 3</td><td></td></tr>
<tr><td>[37]</td><td>Entrée ANA X49/1</td><td></td></tr>
<tr><td>[38]</td><td>Entrée ANA X49/3</td><td></td></tr>
</table>
</div>

![](../_img/p0487-11.png){width=720px}

<span id="page-488"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[39]</td><td>Entrée ANA X49/5</td><td></td></tr>
<tr><td>[133]</td><td>Fieldbus REF 1</td><td></td></tr>
</table>
</div>

21-54 Source retour ext. 3

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Pas de fonction</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre définit l’entrée du variateur à traiter comme la source du signal de retour du contrôleur de boucle fermée 3. Les entrées analogiques X30/11 et X30/12 font référence aux entrées du VLT® General Purpose I/O Card MCB 101.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Pas de fonction</td><td></td></tr>
<tr><td>[1]</td><td>Entrée ANA 53</td><td></td></tr>
<tr><td>[2]</td><td>Entrée ANA 54</td><td></td></tr>
<tr><td>[3]</td><td>Entrée impulsions 29</td><td></td></tr>
<tr><td>[4]</td><td>Entrée impulsions 33</td><td></td></tr>
<tr><td>[7]</td><td>Entrée ANA X30/11</td><td></td></tr>
<tr><td>[8]</td><td>Entrée ANA X30/12</td><td></td></tr>
<tr><td>[9]</td><td>Entrée ANA X42/1</td><td></td></tr>
<tr><td>[10]</td><td>Entrée ANA X42/3</td><td></td></tr>
<tr><td>[11]</td><td>Entrée ANA X42/5</td><td></td></tr>
<tr><td>[15]</td><td>Entrée ANA X48/2</td><td></td></tr>
<tr><td>[16]</td><td>Entrée ANA X49/1</td><td></td></tr>
<tr><td>[17]</td><td>Entrée ANA X49/3</td><td></td></tr>
<tr><td>[18]</td><td>Entrée ANA X49/5</td><td></td></tr>
<tr><td>[19]</td><td>Pressure 3</td><td></td></tr>
<tr><td>[20]</td><td>Pressure 4</td><td></td></tr>
<tr><td>[21]</td><td>Pressure 1</td><td></td></tr>
<tr><td>[22]</td><td>Pressure 2</td><td></td></tr>
<tr><td>[99]</td><td>Normal feedback</td><td></td></tr>
<tr><td>[100]</td><td>Retour du bus 1</td><td></td></tr>
<tr><td>[101]</td><td>Retour du bus 2</td><td></td></tr>
<tr><td>[102]</td><td>Retour bus 3</td><td></td></tr>
<tr><td>[104]</td><td>Sensorless flow</td><td>Nécessite une configuration à l’aide du VLT® Motion Control Tool MCT 10 avec module sans capteur.</td></tr>
</table>
</div>

<span id="page-489"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[105]</td><td>Sensorless pressure</td><td>Nécessite une configuration à l’aide du VLT® Motion Control Tool MCT 10 avec module sans capteur.</td></tr>
<tr><td>[110]</td><td>Air pres. to flow</td><td></td></tr>
</table>
</div>

21-55 Consigne ext. 3

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 ExtPID3Unit</td><td>Type de paramètre :</td><td>Plage, -999999,999 à 999999,999 Ext.PID3Unit</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

La référence de consigne est utilisée dans la boucle fermée étendue 1. La valeur Consigne ext. 1 est ajoutée à la valeur Source référence ext. 3 sélectionnée au paramètre 21-53 Source référence ext. 3.

#### 21-57 Réf. ext. 3 [unité]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 ExtPID3Unit</td><td>Type de paramètre :</td><td>Plage, -999999,999 à 999999,999 Ext.PID3Unit</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Affichage de la valeur de référence du contrôleur de boucle fermée 3.

#### 21-58 Retour ext. 3 [unité]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 ExtPID3Unit</td><td>Type de paramètre :</td><td>Plage, -999999,999 à 999999,999 Ext.PID3Unit</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Affichage de la valeur du signal de retour du contrôleur en boucle fermée 3.

#### 21-59 Sortie ext. 3 [%]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 %</td><td>Type de paramètre :</td><td>Plage, 0 à 100 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Affichage de la valeur de sortie du contrôleur de boucle fermée 3.

## 6.21.8 21-6* PID étendu 3

#### 21-60 Contrôle normal/inverse ext 3

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Normal</td><td>Type de paramètre :</td><td>Option</td></tr>
</table>
</div>

<span id="page-490"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0*]</td><td>Normal</td><td>Réduit la sortie lorsque le signal de retour est supérieur à la référence.</td></tr>
<tr><td>[1]</td><td>Inverse</td><td>Augmente la sortie lorsque le signal de retour est supérieur à la référence.</td></tr>
</table>
</div>

#### 21-41 Gain proportionnel ext 2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0,01</td><td>Type de paramètre :</td><td>Plage, 0=Inactif à 10</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Le gain proportionnel indique le facteur d’amplification de l’erreur entre le signal de retour et la consigne. Si (erreur x gain) se déclenche avec une valeur égale à celle définie dans le paramètre 20-14 Réf./retour maximum, le contrôleur du PID essaie de modifier la fréquence de sortie égale à celle définie dans le paramètre 4-13 Vit.mot., limite supér. [tr/min]/paramètre 4-14 Vitesse moteur limite haute [Hz]. La fréquence de sortie est toutefois limitée par ce réglage.

Calculer l’intervalle proportionnel (erreur entraînant une variation en sortie dans une plage de 0 à 100 %) à l’aide de cette formule :

![](../_img/p0490-06.png){width=196px}

#### 21-62 Tps intégral ext. 3

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>10000 s</td><td>Type de paramètre :</td><td>0,01-10000=Off s</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Au fur et à mesure, l’intégrateur accumule un gain à la sortie du contrôleur du PID tant qu’il y a un écart entre la référence/la consigne et les signaux de retour. Le gain est proportionnel à l’ampleur de l’écart. Cela garantit que l’écart (erreur) est proche de zéro. Si le temps d’intégration est réglé sur une valeur faible, le système réagit rapidement à tout écart. Une valeur trop faible risque toutefois d’affecter la stabilité de contrôle. La valeur définie correspond au temps nécessaire à l’intégrateur pour ajouter un gain égal à la valeur proportionnelle d’un écart donné. Si la valeur est réglée sur 10000, le contrôleur agit comme un contrôleur proportionnel pur avec une bande P fondée sur la valeur définie au paramètre 20-93 Gain proportionnel PID. En l’absence d’écart, la sortie du contrôleur proportionnel est égale à 0.

21-63 Temps de dérivée ext. 3

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 s</td><td>Type de paramètre :</td><td>Plage, 0=Inactif à 10 s</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<span id="page-491"></span>

Le différenciateur ne réagit pas à une erreur constante. Il apporte un gain uniquement lorsque le signal de retour change. Plus le signal de retour change rapidement, plus le gain du différentiateur est important.

#### 21-64 Limit.gain.D gain diff.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>5</td><td>Type de paramètre :</td><td>Plage, 1 à 50</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-1</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

21-66 Ext. 3 On Reference Bandwidth

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>5 %</td><td>Type de paramètre :</td><td>Plage, 0 à 200 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la largeur de bande sur référence. Lorsque l’erreur du régulateur PID (différence entre la référence et le retour) est inférieure à la valeur de ce paramètre, le bit d’état Sur réf. est haut.
