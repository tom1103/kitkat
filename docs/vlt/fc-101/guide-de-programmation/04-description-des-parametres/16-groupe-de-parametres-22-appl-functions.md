# 4.16 Groupe de paramètres 22- Appl. Functions

## 4.16.1 22-0* Miscellaneous

Groupe de paramètres pour des réglages supplémentaires.

#### 22-01 Power Filter Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.50 s</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.02–10.00 s)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-2</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Régler constante de tps pour affichage puiss. filtrée. Une valeur plus élevée assure un affichage plus stable mais une réponse plus lente du système aux changements.

#### 22-02 Sleepmode CL Control Mode

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

En cas de fonctionnement en mode veille, en mode process en boucle fermée. Utiliser ce paramètre pour indiquer si le signal de retour est détecté en mode veille.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Feed. and Speed</td><td>Le signal de retour est détecté avec la vitesse.</td></tr>
<tr><td>[1]</td><td>Speed</td><td>Le signal de retour n’est pas détecté. Seule la vitesse en veille et le temps sont contrôlés.</td></tr>
<tr><td>[2]</td><td>Feedback</td><td>Seul le signal de retour est détecté.</td></tr>
</table>
</div>

<span id="page-180"></span>

#### 22-04 Check Valve Monitor

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] Disabled</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Lorsque cette fonction est activée, le variateur surveille l’état des clapets anti-retour dans le système. En cas de détection d’un clapet anti-retour endommagé, le variateur déclenche l’avertissement 159, Check Valve Failure.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Disabled</td><td>Désactiver la fonction.</td></tr>
<tr><td>[1]</td><td>Enabled</td><td>Activer la fonction.</td></tr>
</table>
</div>

## 4.16.2 22-2* No-Flow Detection

Paramètres de réglage de détection d’absence de débit et de pompe à sec.

Le variateur inclut des fonctions de détection des conditions de charge du système permettant d’arrêter le moteur :

- Détection de puissance faible

L’un de ces deux signaux doit être actif pendant un temps déterminé (paramètre 22-24 No-Flow Delay) avant que l’action sélectionnée ne s’exécute. Actions possibles à sélectionner (paramètre 22-23 No-Flow Function) :

- No action

- Warning

- Alarm

- Sleep mode

#### Détect.abs. débit

![](../_img/p0180-15.png){width=684px}

**Illustration 18: Détect.abs. débit**

Cette fonction permet de détecter l’absence de débit dans des systèmes de pompe où toutes les soupapes peuvent être fermées. Peut être utilisée lorsqu’elle est contrôlée par le régulateur PI intégré au variateur ou par un régulateur PI externe. Programmer la configuration réelle au paramètre 1-00 Configuration Mode.

Mode de configuration du

- régulateur PI intégré : boucle fermée.

- régulateur PI externe : boucle ouverte.

<span id="page-181"></span>

**REMARQUE**

Procéder à l’ajustement d’absence de débit avant de configurer les paramètres du régulateur PI.

**Tableau 19: Détect.abs. débit**

![](../_img/p0181-04.png){width=708px}

La détection d’absence de débit repose sur la mesure de la vitesse et de la puissance. À une certaine vitesse, le variateur calcule la puissance en l’absence de débit.

Cette cohérence est établie selon le réglage de 2 ensembles de vitesse et de leur puissance associée sans débit. En surveillant la

puissance, il est possible de détecter des conditions d’absence de débit dans des systèmes présentant une pression d’aspiration variable ou si la courbe de la pompe est plate à basse vitesse.

Les deux ensembles de données doivent être basés sur la mesure de la puissance à environ 50 % et 85 % de la vitesse maximum avec les soupapes fermées. Les données sont programmées dans le groupe de paramètres 22-3* No-Flow Power Tuning.

Activer et mettre en service la détection d’absence de débit dans le paramètre 22-23 No-Flow Function et dans le groupe de paramètres 22-3* No-Flow Power Tuning.

#### 22-23 No-Flow Function

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] Off</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Sélectionner l’action à effectuer en cas de détection d’une absence de débit ou d’une vitesse minimum.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th></tr>
<tr><td>[0]*</td><td>Off</td></tr>
<tr><td>[1]</td><td>Sleep mode</td></tr>
</table>
</div>

<span id="page-182"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th></tr>
<tr><td>[2]</td><td>Warning</td></tr>
<tr><td>[3]</td><td>Alarm</td></tr>
</table>
</div>

#### 22-24 No-Flow Delay

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>10 s</td><td><strong>Type de paramètre :</strong></td><td>Plage (1–600 s)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Régler la temporisation avant que l’action définie au paramètre 22-23 No-Flow Function n’ait lieu si une condition d’absence de débit est détectée.

#### Détection de pompe à sec

Si la pompe est à sec (faible consommation d’énergie, vitesse élevée), la détection d’absence de débit peut également être utilisée pour la détection avec le régulateur PI intégré et un régulateur PI externe.

Les deux conditions de signal de pompe à sec sont les suivantes :

- Puissance consommée inférieure au niveau d’absence de débit.

- Pompe fonctionnant en boucle ouverte à la vitesse ou référence maximale (la plus basse des deux).

Le signal doit être actif pendant un temps déterminé (paramètre 22-27 Dry Pump Delay) avant que l’action sélectionnée ne s’exécute. Les actions possibles peuvent être sélectionnées au paramètre 22-26 Dry Pump Function.

#### 22-26 Dry Pump Function

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] Off</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Choisir l’action souhaitée pour le fonctionnement à sec de la pompe.

**REMARQUE**

Pour les variateurs équipés d’un bipasse à vitesse constante, si une fonction de bipasse automatique démarre le bipasse dans des conditions d’alarme persistantes, désactiver la fonction de bipasse automatique lorsque [2] Alarm ou [3] Man. Reset Alarm est sélectionné en tant que fonction de pompe à sec.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Off</td><td>Cette fonction n’est pas active.</td></tr>
<tr><td>[1]</td><td>Warning</td><td>Le variateur continue de fonctionner, mais active un avertissement (avertissement 93, dry pump). Une sortie digitale du variateur ou un bus de communication série peut transmettre l’avertissement à un autre équipement.</td></tr>
</table>
</div>

<span id="page-183"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[2]</td><td>Alarm</td><td>Le variateur cesse de fonctionner et active une alarme (alarme 93, dry pump). Une sortie digitale du variateur ou un bus de communication série peut transmettre l’alarme à un autre équipement.</td></tr>
<tr><td>[3]</td><td>Man. Reset Alarm</td><td>Le variateur cesse de fonctionner et active une alarme (alarme 93, dry pump). Une sortie digitale du variateur ou un bus de communication série peut transmettre l’alarme à un autre équipement. Si cette option est sélectionnée et si la condition<br>de pompe à sec est détectée, le variateur peut uniquement être réinitialisé manuellement.</td></tr>
</table>
</div>

**REMARQUE**

Lorsque [2] Alarm est sélectionné, ne pas régler le paramètre 14-20 Reset Mode sur [13] Infinite auto reset. Cela entraîne un cycle continu de fonctionnement et d’arrêt du variateur en cas de détection de pompe à sec.

#### 22-27 Dry Pump Delay

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>10 s</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–600 s)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Régler la temporisation avant que l’action définie au paramètre 22-26 Dry Pump Function n’ait lieu si une condition de pompe à sec est détectée.

## 4.16.3 22-3* No-Flow Power Tuning

Paramètres de réglage de détection de puissance faible pour la fonction d’absence de débit.

#### 22-30 No-Flow Power

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.00 kW</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.00–1000.00 kW)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-2</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Lecture de puissance sans débit calculée à vitesse réelle.

#### 22-31 Power Correction Factor

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>100%</td><td><strong>Type de paramètre :</strong></td><td>Plage (1–400%)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Régler une correction si la détection d’absence de débit réagit à une valeur de puissance trop basse ou haute.

#### 22-33 Low Speed [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.0 Hz</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.0–400.0 Hz)</td></tr>
</table>
</div>

<span id="page-184"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-1</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Régler la fréquence de sortie utilisée pour enregistrer la puissance d’absence de débit à vitesse faible.

#### 22-34 Low Speed Power [kW]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.00 kW</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.00–5.50 kW)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-2</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Régler la puissance sans débit à vitesse faible.

#### 22-37 High Speed [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.0 Hz</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.0–400.0 Hz)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-1</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Régler la fréquence de sortie utilisée pour enregistrer la puissance d’absence de débit à vitesse élevée.

#### 22-38 High Speed Power [kW]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.00 kW</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.00–5.50 kW)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-2</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Régler la puissance sans débit à vitesse élevée.

#### Séquence de réglage de la puissance d’absence de débit

**REMARQUE**

Régler le paramètre 1-03 Torque Characteristics avant l’ajustement.

**1.** Pour arrêter le débit, fermer la vanne principale.

**2.** Faire fonctionner le moteur jusqu’à ce que le système atteigne la température de service normale.

**3.** Appuyer sur la touche [ _Hand On_ ] du LCP et régler la vitesse à environ 85 % de la vitesse nominale. Noter la vitesse exacte.

**4.** Relever la puissance consommée en consultant la puissance réelle dans la ligne de données du LCP ou appeler le paramètre 16-10 Power [kW] dans le Main Menu. Noter la puissance affichée.

**5.** Modifier la vitesse à environ 50 % de la vitesse nominale. Noter la vitesse exacte.

**6.** Relever la puissance consommée en consultant la puissance réelle dans la ligne de données du LCP ou appeler le paramètre 16-10 Power [kW] dans le Main Menu. Noter la puissance affichée.

**7.** Programmer les vitesses utilisées au paramètre 22-33 Low Speed [Hz] et au paramètre 22-37 High Speed [Hz].

**8.** Programmer les valeurs de puissance associées au paramètre 22-34 Low Speed Power [kW] et au paramètre 22-38 High Speed Power [kW].

<span id="page-185"></span>

**9.** Revenir en arrière en appuyant sur [ _Auto On_ ] ou [ _Off_ ].

## 4.16.4 22-4* Sleep Mode

Le mode veille permet au variateur de s’arrêter de lui-même dans les situations où le système est équilibré. Cette fonction économise de l’énergie et évite des problèmes de pression trop haute, d’eau trop froide dans les tours de refroidissement et d’accumulation de pressurisation dans le système. Ceci est également important, car certaines applications empêchent le variateur de ramener le moteur à une vitesse basse. Cela entraîne un risque de dommage pour les pompes, de lubrification insuffisante des multiplicateurs et d’instabilité des ventilateurs.

Le contrôleur de veille a deux fonctions importantes :

- la capacité de se mettre en veille au bon moment ;

- la capacité d’abandonner le mode veille au bon moment.

L’objectif est de laisser le variateur en mode veille le plus longtemps possible pour éviter un cycle de marche/arrêt fréquent du moteur tout en maintenant les variables du système contrôlé dans une plage acceptable.

**REMARQUE**

Le mode veille n’est pas actif tant que la référence locale l’est (régler manuellement la vitesse à l’aide des touches de navigation du LCP). Le mode veille ne fonctionne pas en mode Hand on. Effectuer la configuration auto en boucle ouverte avant de régler l’entrée/sortie en boucle fermée.

#### 22-40 Minimum Run Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>10 s</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–600 s)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Régler la durée de fonctionnement minimum souhaitée pour le moteur après une commande de démarrage (entrée digitale ou bus) avant l’accès au mode veille.

#### 22-41 Minimum Sleep Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>10 s</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–600 s)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Régler le temps de maintien minimum en mode veille. Ce paramètre est prioritaire sur les conditions de réveil.

#### 22-43 Wake-Up Speed [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>10.0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.0–400.0)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-1</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

À utiliser uniquement si le paramètre 1-00 Configuration Mode est réglé sur [0] Open loop et si la référence de vitesse est appliquée par un contrôleur externe. Régler la vitesse de référence au niveau correspondant à la désactivation du mode veille. La vitesse de réveil ne doit pas dépasser le réglage du paramètre 4-14 Motor Speed High Limit [Hz].

<span id="page-186"></span>

#### 22-44 Wake-Up Ref./FB Diff

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>10%</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–100%)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

À utiliser uniquement si le paramètre 1-00 Configuration Mode est réglé sur [3] Process Closed Loop et si le régulateur PI intégré est utilisé pour contrôler la pression. Régler la chute de pression autorisée en pourcentage de la consigne de pression (Pset) avant d’annuler le mode veille.

#### 22-45 Setpoint Boost

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0%</td><td><strong>Type de paramètre :</strong></td><td>Plage (-100–100%)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Int8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

À utiliser uniquement si le paramètre 1-00 Configuration Mode est réglé sur [3] Process Closed Loop et si le régulateur PI intégré est utilisé. Dans les systèmes avec contrôle permanent de la pression par exemple, il est avantageux d’augmenter la pression du système avant l’arrêt du moteur. Le temps d’arrêt du moteur est alors allongé, ce qui évite d’arrêter/démarrer fréquemment. Régler la surpression/ surtempérature requise en pourcentage de la consigne de pression (Pset)//température avant d’accéder au mode veille. Si le réglage équivaut à 5 %, la pression de suralimentation correspond à Psetx1,05. Il est possible d’utiliser des valeurs négatives, pour le contrôle de tour de refroidissement par exemple, où un changement négatif est nécessaire.

#### 22-46 Maximum Boost Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>60 s</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–600 s)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

À utiliser uniquement si le paramètre 1-00 Configuration Mode est réglé sur [3] Process Closed Loop et si le régulateur PI intégré est utilisé pour contrôler la pression. Régler la durée maximum admissible du mode de suralimentation. Si la durée définie est dépassée, le variateur passe en mode veille sans attendre l’obtention de la pression de suralimentation définie.

#### 22-47 Sleep Speed [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.0–400.0)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-1</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Régler la vitesse sous laquelle le variateur bascule en mode veille.

#### 22-48 Sleep Delay Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 s</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–3600 s)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

<span id="page-187"></span>

Régler la durée pendant laquelle le moteur attend avant de passer en mode veille lorsque la condition d’accès au mode veille est satisfaite.

#### 22-49 Wake-Up Delay Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 s</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–3600 s)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Régler la durée pendant laquelle le moteur attend avant de sortir du mode veille lorsque la condition de réveil est satisfaite.

#### Fonctionnement du mode veille en boucle ouverte

**1.** La vitesse du moteur est inférieure à la vitesse définie au paramètre 22-47 Sleep Speed [Hz]. Le moteur fonctionne depuis plus longtemps que la période définie au paramètre 22-40 Minimum Run Time. L’état de veille dure plus longtemps que la période définie au paramètre 22-48 Sleep Delay Time.

**2.** Le variateur fait décélérer le moteur jusqu’au paramètre 1-82 Min Speed for Function at Stop [Hz].

**3.** Le variateur active le paramètre 1-80 Function at Stop. Le variateur est maintenant en mode veille.

**4.** Le variateur compare la consigne de vitesse au paramètre 22-43 Wake-Up Speed [Hz] pour détecter une situation de réveil.

**5.** La consigne de vitesse est supérieure au paramètre 22-43 Wake-Up Speed [Hz]. L’état de veille a duré plus longtemps que la période définie au paramètre 22-41 Minimum Sleep Time. L’état de réveil dure plus longtemps que la période définie au paramètre 22-49 Wake-Up Delay Time. Le variateur est désormais sorti du mode veille.

**6.** Revenir à un contrôle de vitesse en boucle ouverte (vitesse du moteur accélérant jusqu’à la consigne de vitesse).

#### Fonctionnement en mode veille en boucle fermée

**1.** Le variateur passe en état de surpression si l’une des conditions suivantes est remplie.

   - **a.** Si le paramètre 22-02 Sleepmode CL Control Mode est réglé sur [0] Normal :

## Ü

   - La vitesse du moteur est inférieure à la valeur du paramètre 22-47 Sleep Speed [Hz].

   - Le signal de retour est supérieur à la référence.

   - Le moteur fonctionne depuis plus longtemps que la période définie au paramètre 22-40 Minimum Run Time.

   - L’état de veille dure plus longtemps que la période définie au paramètre 22-48 Sleep Delay Time.

- **b.** Si le paramètre 22-02 Sleepmode CL Control Mode est réglé sur [1] Simplified :

## Ü

      - La vitesse du moteur est inférieure à la valeur du paramètre 22-47 Sleep Speed [Hz].

      - Le moteur fonctionne depuis plus longtemps que la période définie au paramètre 22-40 Minimum Run Time.

      - L’état de veille dure plus longtemps que la période définie au paramètre 22-48 Sleep Delay Time.

   - **c.** Si le paramètre 22-45 Setpoint Boost n’est pas défini, le variateur passe en mode veille.

**2.** Une fois le temps défini au paramètre 22-46 Maximum Boost Time écoulé, le variateur fait décélérer le moteur jusqu’à la vitesse définie au paramètre 1-82 Min Speed for Function at Stop [Hz].

**3.** Le variateur active le paramètre 1-80 Function at Stop. Le variateur est maintenant en mode veille.

<span id="page-188"></span>

**4.** Le variateur sort du mode veille lorsque l’erreur entre la référence et le signal de retour est supérieure à la valeur du paramètre 22-44 Wake-Up Ref./FB Diff, que le temps de veille est plus long que le temps défini au paramètre 22-41 Minimum Sleep Time, et que l’état de réveil dure plus longtemps que la période définie au paramètre 22-48 Sleep Delay Time.

**5.** Le variateur revient à un contrôle en boucle fermée.

## 4.16.5 22-5* End of Curve

La condition de fin de courbe se produit lorsqu’une pompe produit un volume important pour garantir la pression définie. Cela peut survenir en cas de fuite dans le système des conduites de distribution après la pompe, entraînant le fonctionnement de la pompe en fin de courbe. Si le retour est en dessous de la consigne pour la pression requise pendant une durée définie (paramètre 22-51 End of Curve Delay) et que la pompe fonctionne à la vitesse maximale définie au paramètre 4-14 Motor Speed High Limit [Hz], la fonction sélectionnée au paramètre 22-50 End of Curve Function est exécutée.

Il est possible d’obtenir un signal sur l’une des sorties digitales en sélectionnant [192] End of curve dans le groupe de paramètres 5-3* Digital Outputs et/ou dans le groupe de paramètres 5-4* Relays. Le signal est présent lorsque la condition de fin de courbe apparaît et que la sélection au paramètre 22-50 End of Curve Function est différente de [0] Off.

La fonction de fin de courbe peut être utilisée uniquement lors du fonctionnement avec le contrôleur du PID intégré ([3] Process Closed Loop au paramètre 1-00 Configuration Mode).

#### 22-50 End of Curve Function

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] Off</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Sélectionner l’action à effectuer en cas de détection de fonctionnement en fin de courbe.

**REMARQUE**

Pour les variateurs équipés d’un bipasse à vitesse constante, si une fonction de bipasse automatique démarre le bipasse dans des conditions d’alarme persistantes, désactiver la fonction de bipasse automatique [2] Alarm ou [3] Man. Reset Alarm est sélectionné pour la fonction de fin de courbe.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Off</td><td>Cette fonction n’est pas active.</td></tr>
<tr><td>[1]</td><td>Warning</td><td>Le variateur continue de fonctionner, mais active un avertissement (avertissement 94, end of curve). Une sortie digitale du<br>variateur ou un bus de communication série peut transmettre l’avertissement à un autre équipement.</td></tr>
<tr><td>[2]</td><td>Alarm</td><td>Le variateur cesse de fonctionner et active une alarme (alarme 94, end of curve). Une sortie digitale du variateur ou un bus<br>de communication série peut transmettre l’alarme à un autre équipement.</td></tr>
<tr><td>[3]</td><td>Man. Reset Alarm</td><td>Le variateur cesse de fonctionner et active une alarme (avertissement 94, end of curve). Une sortie digitale du variateur ou un bus de communication série peut transmettre l’alarme<br>à un autre équipement. Si cette option est sélectionnée et si<br>la condition de fin de courbe est détectée, le variateur peut uniquement être réinitialisé manuellement.</td></tr>
</table>
</div>

<span id="page-189"></span>

**REMARQUE**

Lorsque [2] Alarm est sélectionné, ne pas régler le paramètre 14-20 Reset Mode sur [13] Infinite auto reset. Cela entraîne un cycle continu de fonctionnement et d’arrêt du variateur en cas de détection de pompe à sec.

#### 22-51 End of Curve Delay

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>10 s</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–600 s)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Lors de la détection d’une condition de fin de courbe, une temporisation est activée. À l’expiration de la temporisation définie dans ce paramètre, et lorsque la condition de fin de courbe est constante sur la totalité de la période, la fonction réglée au paramètre 22-50 End of Curve Function est activée. Si la condition disparaît avant l’expiration de la temporisation, cette dernière est réinitialisée.

## 4.16.6 22-6* Broken Belt Detection

Paramètres de réglage de détection de courroie cassée. La fonction contrôle le couple moteur.

Utiliser la détection de courroie cassée aussi bien dans des systèmes en boucle fermée qu’en boucle ouverte pour des pompes et des ventilateurs. Si le couple moteur estimé (courant) est inférieur à la valeur de couple de courroie cassée (courant) (paramètre 22-61 Broken Belt Torque), et que la fréquence de sortie du variateur est supérieure ou égale à 15 Hz, le paramètre 22-60 Broken Belt Function) s’exécute.

#### 22-60 Broken Belt Function

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] Off</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Sélectionner l’action à exécuter si la condition de courroie cassée est détectée.

**REMARQUE**

Ne pas régler le paramètre 14-20 Reset Mode sur [13] Infinite auto reset, lorsque le paramètre 22-60 Broken Belt Function est réglé sur [2] Trip. Cela entraîne un cycle continu de fonctionnement et d’arrêt du variateur en cas de détection d’une condition de courroie cassée.

**REMARQUE**

Si la fonction de bipasse automatique est activée, le bipasse démarre quand le variateur connaît une condition d’alarme persistante. Dans ce cas, désactiver la fonction de bipasse automatique si [2] Trip est sélectionné en tant que fonction de courroie cassée.

<span id="page-190"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Off</td><td>Cette fonction n’est pas active.</td></tr>
<tr><td>[1]</td><td>Warning</td><td>Le variateur continue de fonctionner, mais il émet un avertissement de courroie cassée (avertissement 95, Broken Belt). Une sortie digitale du variateur ou un bus de communication série peut transmettre l’avertissement à un autre équipement.</td></tr>
<tr><td>[2]</td><td>Trip</td><td>Le variateur cesse de fonctionner et émet une alarme de courroie cassée (alarme 95, Broken Belt). Une sortie digitale du variateur ou un bus de communication série peut transmettre l’alarme à un autre équipement.</td></tr>
</table>
</div>

#### 22-61 Broken Belt Torque

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>10%</td><td><strong>Type de paramètre :</strong></td><td>Plage (5–100%)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Règle le couple de courroie cassée sous forme de pourcentage du couple moteur nominal.

#### 22-62 Broken Belt Delay

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>10 s</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–600 s)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Régler le temps pendant lequel les conditions de courroie cassée doivent être actives avant que l’action sélectionnée au paramètre 22-60 Broken Belt Function ne soit exécutée.

## 4.16.7 22-8* Flow Compensation

Dans certaines applications, il n’est pas possible de placer un capteur de pression à un point distant du système : le capteur ne peut être placé que près de la sortie de ventilateur/pompe. La compensation du débit se fait en réglant la consigne en fonction de la fréquence de sortie qui est pratiquement proportionnelle au débit. Cela compense ainsi les pertes plus élevées à des débits plus élevés.

HDESIGN (pression requise) est la consigne pour le fonctionnement en boucle fermée (PI) du variateur, qui est définie pour un fonctionnement en boucle fermée sans compensation du débit.

![](../_img/p0190-11.png){width=291px}

**Illustration 19: Réglage de la compensation du débit**

<span id="page-191"></span>

Deux méthodes peuvent être employées, selon que l’on connaît ou non la vitesse au point de travail de conception du système.

**Tableau 20: Vitesse au point de fonctionnement connue/inconnue**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Paramètre utilisé</strong></th><th><strong>Vitesse au point de fonctionnement CONNUE</strong></th><th><strong>Vitesse au point de fonctionnement INCONNUE</strong></th></tr>
<tr><td>Paramètre 22-80 Flow Compensation</td><td>+</td><td>+</td></tr>
<tr><td>Paramètre 22-81 Square-linear Curve Approximation</td><td>+</td><td>+</td></tr>
<tr><td>Paramètre 22-82 Work Point Calculation</td><td>+</td><td>+</td></tr>
<tr><td>Paramètre 22-84 Speed at No-Flow [Hz]</td><td>+</td><td>+</td></tr>
<tr><td>Paramètre 22-86 Speed at Design Point [Hz]</td><td>+</td><td>-</td></tr>
<tr><td>Paramètre 22-87 Pressure at No-Flow Speed</td><td>+</td><td>+</td></tr>
<tr><td>Paramètre 22-88 Pressure at Rated Speed</td><td>-</td><td>+</td></tr>
<tr><td>Paramètre 22-89 Flow at Design Point</td><td>-</td><td>+</td></tr>
<tr><td>Paramètre 22-90 Flow at Rated Speed</td><td>-</td><td>+</td></tr>
</table>
</div>

#### 22-80 Flow Compensation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] Disabled</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Disabled</td><td>Désactive la compensation du débit de la consigne.</td></tr>
<tr><td>[1]</td><td>Enabled</td><td>Active la compensation du débit de la consigne.</td></tr>
</table>
</div>

#### 22-81 Square-linear Curve Approximation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>100%</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–100%)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Régler la forme de la courbe de contrôle. 0 % = ligne droite, 100 % = parabole max.

#### 22-82 Work Point Calculation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] Disabled</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Disabled</td><td>Désactive le calcul du point de travail à vitesse nominale.</td></tr>
<tr><td>[1]</td><td>Enabled</td><td>Active le calcul du point de travail à vitesse nominale.</td></tr>
</table>
</div>

<span id="page-192"></span>

#### 22-84 Speed at No-Flow [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.0–400.0 Hz)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-1</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Régler la vitesse du moteur en Hz à laquelle débit = 0 et la pression min. est obtenue.

#### 22-86 Speed at Design Point [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.0–400.0 Hz)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-1</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Régler la vitesse du moteur en Hz à laquelle le point de travail de conception du système est obtenu.

#### 22-87 Pressure at No-Flow Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.000</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.000–4999.000)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-3</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Régler la valeur de pression correspondant à la vitesse sans débit.

#### 22-88 Pressure at Rated Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>4999.000</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.000–4999.000)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-3</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Régler la valeur de pression correspondant à la pression à la vitesse nominale.

#### 22-89 Flow at Design Point

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.000</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.000–4999.000)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-3</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Int32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Régler la valeur du débit correspondant au débit au point de fonctionnement.

#### 22-90 Flow at Rated Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.000</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.000–4999.000)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-3</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Int32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

<span id="page-193"></span>

Régler la valeur du débit correspondant au débit à la vitesse nominale.
