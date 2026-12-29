# 4.18 Groupe de paramètres 24- Appl. Functions 2

## 4.18.1 24-0* Fire Mode

**ATTENTION**

#### DOMMAGES MATÉRIELS ET BLESSURES

La non-interruption du variateur en raison du fonctionnement du mode incendie risque de provoquer une surpression et d’endommager le système et ses composants, notamment les registres et conduits d’air. Le variateur lui-même risque d’être endommagé et peut entraîner des dommages ou provoquer un incendie.

l Vérifier que le système est conçu correctement et que les composants utilisés sont soigneusement sélectionnés.

- Vérifier que les systèmes de ventilation fonctionnant dans des applications liées à la sécurité des personnes sont homologués par les services locaux de protection contre l’incendie.

<span id="page-194"></span>

#### Contexte

Le mode incendie est utilisé dans les situations critiques, lorsqu’il est impératif que le moteur continue à fonctionner, quelles que soient les fonctions de protection normale du variateur. Il peut s’agir de ventilateurs d’aération dans les tunnels ou les cages d’escaliers par exemple, où le fonctionnement continu du ventilateur facilite l’évacuation sûre du personnel en cas d’incendie. Certaines options de la fonction mode incendie permettent de ne pas tenir compte des conditions d’alarme et d’arrêt et de laisser ainsi le moteur fonctionner sans interruption.

#### Activation

Le mode incendie est activé uniquement via les bornes d’entrées digitales. Voir le groupe de paramètres 5-1* Digital Inputs.

#### Messages affichés

Lorsque le mode incendie est activé, l’affichage affiche le message d’état _Fire Mode_ . Une fois le mode incendie désactivé, le message d’état disparaît.

Si une alarme affectant la garantie (voir le paramètre 24-09 FM Alarm Handling) se produit alors que le variateur est en mode incendie, l’affichage affiche le message d’état _Fire Mode Limits Exceeded_ . Une fois que ce message d’état s’affiche, il reste affiché tant qu’un cycle de mise hors/sous tension n’a pas été effectué. Le variateur enregistre et mémorise automatiquement la condition, et la garantie est annulée si le variateur est renvoyé à des fins d’entretien. Il est possible de configurer les sorties digitales et relais pour les messages d’état _Fire Mode Active_ . Voir le groupe de paramètres 5-3* Digital Outputs et le groupe de paramètres 5-4* Relays. Accéder aux messages d’état _Fire Mode_ et _Fire Mode Limits Exceeded_ via le mot d’état élargi.

**Tableau 21: Messages affichés en mode incendie**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Message</strong></th><th><strong>Type</strong></th><th><strong>LCP</strong></th><th><strong>Message</strong></th><th><strong>Mot d’avertissement 2</strong></th><th><strong>Mot d’état élargi 2</strong></th></tr>
<tr><td>Fire Mode</td><td>État</td><td>+</td><td>+</td><td></td><td>+(bit 25)</td></tr>
<tr><td>Fire Mode Limits Exceeded</td><td>État</td><td>+</td><td>+</td><td></td><td>+(bit 27)</td></tr>
</table>
</div>

#### Journal

Le journal du mode incendie donne une vue d’ensemble des événements liés au mode incendie, voir aussi le groupe de paramètres 18-1* Fire Mode Log. Le journal comporte au maximum les 10 derniers événements. Fire Mode Limits Exceeded a une priorité supérieure à Fire Mode Active. Le journal ne peut pas être remis à zéro.

Les événements suivants sont enregistrés :

- Mode incendie activé.

- Fire Mode Limits Exceeded (alarmes affectant la garantie).

Toutes les autres alarmes survenant lorsque le mode incendie est actif sont enregistrées comme d’habitude.

**REMARQUE**

Lors d’un fonctionnement en mode incendie, toutes les commandes d’arrêt du variateur sont ignorés, y compris roue libre, lâchage et verrouillage externe.

**REMARQUE**

Si la commande [11] Start Reversing est définie sur une borne d’entrée digitale au paramètre 5-10 Terminal 18 Digital Input, le variateur interprète cela comme une commande d’inversion.

#### 24-00 FM Function

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] Disabled</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
</table>
</div>

<span id="page-195"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Sélectionner la fonction à exécuter au passage en mode incendie.

|||**REMARQUE**||
|---|---|---|---|
|En mode incendie, les alarmes sont générées ou ignorées selon la sélection faite au paramètre 24-09 FM Alarm Handling .||||
|**Option**|**Nom**||**Description**|
|[0]*|Disabled||La fonction mode incendie n’est pas active.|
|[1]|Forward with Single-Ref||Dans ce mode, le moteur continue à tourner dans le sens horaire.<br>La référence provient du paramètre 24-05 FM Preset Reference .|
|[2]|Reverse with Single-Ref||Dans ce mode, le moteur continue à tourner dans le sens<br>antihoraire. La référence provient du paramètre 24-05 FM Preset<br>Reference .|
|[3]|Coast||Quand ce mode est actif, la sortie est désactivée et le moteur peut<br>se mettre en roue libre jusqu’à l’arrêt. Lorsque le paramètre 24-01<br>Fire Mode Configuration est réglé sur [3] Closed Loop , ce mode ne<br>peut pas être sélectionné.|
|[4]|Fwd/Rev with Single-Ref||Dans ce mode, le moteur continue à tourner dans le sens<br>horaire. Lors de la réception d’un signal d’inversion, le moteur<br>fonctionne dans le sens antihoraire. Si le paramètre 24-01 Fire<br>Mode Configuration est réglé sur [3] Closed Loop , le moteur<br>ne peut pas fonctionner dans le sens antihoraire. La référence<br>provient du paramètre 24-05 FM Preset Reference .|
|[5]|Forward with Multi-Ref||Dans ce mode, le moteur continue à tourner dans le sens<br>horaire. La référence provient du paramètre 24-08 Mul FM Preset<br>Reference .|
|[6]|Reverse with Multi-Ref||Dans ce mode, le moteur continue à tourner dans le sens<br>antihoraire. La référence provient du paramètre 24-08 Mul FM<br>Preset Reference .|
|[7]|Fwd/Rev with Multi-Ref||Dans ce mode, le moteur continue à tourner dans le sens<br>horaire. Lors de la réception d’un signal d’inversion, le moteur<br>fonctionne dans le sens antihoraire. Si le paramètre 24-01 Fire<br>Mode Configuration est réglé sur [3] Closed Loop , le moteur<br>ne peut pas fonctionner dans le sens antihoraire. La référence<br>provient du paramètre 24-08 Mul FM Preset Reference .|

#### 24-01 Fire Mode Configuration

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] Open Loop</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Sélectionner pour utiliser les fonctionnements en boucle ouverte ou fermée.

<span id="page-196"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Open Loop</td><td>Sélectionner le fonctionnement en boucle ouverte.</td></tr>
<tr><td>[3]</td><td>Process Closed Loop</td><td>La vitesse du moteur est déterminée par une référence provenant du régulateur PI intégré qui change la vitesse du moteur dans le cadre d’un processus de contrôle en boucle fermée (une pression ou un débit constant, par exemple). Configurer le régulateur PI dans le groupe de paramètres 20-8* PI Basic Setting et le groupe de paramètres 20-9* PI Controller.</td></tr>
</table>
</div>

**REMARQUE**

Lorsque ce paramètre est réglé sur [3] Process Closed Loop, les commandes _Reversing_ et _Start Reversing_ n’inversent pas le sens du moteur.

#### 24-03 Fire Mode Min Reference

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (-4999.000–4999.000 FireModeUnit)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-3</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Int32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

La référence minimale est la valeur minimum pouvant être obtenue en additionnant les références. La valeur et l’unité de la référence minimale correspondent à la configuration du paramètre 1-00 Configuration Mode et à l’unité du paramètre 20-12 Reference/Feedback Unit.

#### 24-04 Fire Mode Max Reference

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (-4999.000–4999.000 FireModeUnit)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-3</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Int32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

La référence maximale est la valeur maximum pouvant être obtenue en additionnant toutes les références. La valeur et l’unité de la référence maximale correspondent à la configuration du paramètre 1-00 Configuration Mode et à l’unité du paramètre 20-12 Reference/ Feedback Unit.

#### 24-05 FM Preset Reference

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0%</td><td><strong>Type de paramètre :</strong></td><td>Plage (-100–100%)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Int16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Saisir la référence prédéfinie/la consigne requise sous forme de pourcentage de la référence maximale du mode incendie réglée en Hz.

#### 24-06 Fire Mode Reference Source

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] No function</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
</table>
</div>

<span id="page-197"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Sélectionner l’entrée à utiliser pour le signal de référence du mode incendie.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th></tr>
<tr><td>[0]*</td><td>No function</td></tr>
<tr><td>[1]</td><td>Analog input 53</td></tr>
<tr><td>[2]</td><td>Analog input 54</td></tr>
<tr><td>[7]</td><td>Pulse input 29</td></tr>
</table>
</div>

![](../_img/p0197-04.png){width=364px}

#### 24-07 Fire Mode Feedback Source

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] No function</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Ce par. définit quelle entrée du variateur devrait être traitée comme la source du signal de retour.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th></tr>
<tr><td>[0]*</td><td>No function</td></tr>
<tr><td>[1]</td><td>Analog input 53</td></tr>
<tr><td>[2]</td><td>Analog input 54</td></tr>
<tr><td>[3]</td><td>Pulse input 29</td></tr>
<tr><td>[100]</td><td>Bus feedback 1</td></tr>
<tr><td>[101]</td><td>Bus feedback 2</td></tr>
</table>
</div>

#### 24-08 Mul FM Preset Reference

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.00%</td><td><strong>Type de paramètre :</strong></td><td>Plage (-100.00–100.00%), tableau [8]</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-2</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Int16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Saisir réf. prédéfinie multiple/consigne requise pour fct en mode incendie. Pour sélectionner les références dédiées, sélectionner le bit de référence de mode incendie 0/1/2 [190], [191], ou [192] pour les entrées digitales correspondantes dans le groupe de paramètres 5-1* Digital Inputs.

#### 24-09 FM Alarm Handling

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[1] Trip, Crit.Alarms</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

Ce par. permet de tester le fct en mode incendie, mais tous les états d’alarme sont activés normalement (reset manuel).

<span id="page-198"></span>

**REMARQUE**

Certaines alarmes peuvent affecter la durée de vie du variateur. Si l’une de ces alarmes ignorées survient en mode incendie, un journal de cet événement est enregistré dans le journal du mode incendie.

Dans ce journal, les 10 derniers événements d’alarmes affectant la garantie, l’activation et la désactivation du mode incendie sont enregistrés.

**REMARQUE**

Le réglage du paramètre 14-20 Reset Mode n’est pas pris en compte si le mode incendie est actif (voir le groupe de paramètres 24-0* Fire Mode).

**Tableau 22: Trait.alarm.mode incendie**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>N° défaut</strong></th><th><strong>Texte de défaut</strong></th><th><strong>Alarmes critiques</strong></th><th><strong>Alarmes affectant la garantie</strong></th></tr>
<tr><td>4</td><td>Mains Ph. Loss</td><td>–</td><td>x</td></tr>
<tr><td>7</td><td>DC overvolt</td><td>x</td><td>–</td></tr>
<tr><td>8</td><td>DC undervolt</td><td>x</td><td>–</td></tr>
<tr><td>9</td><td>Inverter Overld.</td><td>–</td><td>x</td></tr>
<tr><td>13</td><td>Overcurrent</td><td>x</td><td>–</td></tr>
<tr><td>14</td><td>Earth Fault</td><td>x</td><td>–</td></tr>
<tr><td>16</td><td>Short Circuit</td><td>x</td><td>–</td></tr>
<tr><td>38</td><td>Internal Fault</td><td>x</td><td>–</td></tr>
<tr><td>69</td><td>Pwr. Card Temp</td><td>–</td><td>x</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Trip+Reset, Critical Alarms</td><td>Si ce mode est sélectionné, le variateur continue à fonctionner, ignorant la plupart des alarmes, même si cela peut endommager le variateur. Des alarmes critiques sont des alarmes qui ne peuvent pas être supprimées mais une tentative de redémarrage est possible (reset automatique à l’infini).</td></tr>
<tr><td>[1]*</td><td>Trip, Crit. Alarms</td><td>En cas d’alarme critique, le variateur s’arrête et ne redémarre pas automatiquement (reset manuel).</td></tr>
<tr><td>[2]</td><td>Trip, All Alarms/Test</td><td>Il est possible de tester le fonctionnement en mode incendie, mais tous les états d’alarme sont activés normalement (reset manuel).</td></tr>
</table>
</div>

## 4.18.2 24-1* Drive Bypass

En cas de roue libre en mode incendie (voir le paramètre 24-00 FM Function), le variateur comporte une fonction permettant d’activer automatiquement un bipasse électromécanique externe.

Le bipasse fait commuter le moteur sur une exploitation directe sur le secteur. L’une des sorties digitales ou l’un des relais du variateur active le bipasse externe, selon la programmation du groupe de paramètres 5-3* Digital Outputs ou du groupe de paramètres 5-4* Relays.

**REMARQUE**

Le bipasse variateur ne peut pas être désactivé si le mode incendie est activé. Il faut soit annuler le signal de commande du mode incendie, soit couper l’alimentation du variateur.

<span id="page-199"></span>

Lorsque la fonction bipasse variateur est activée, l’affichage du LCP affiche le message d’état _Drive bypass_ . Ce message est prioritaire par rapport aux messages d’état du mode incendie. Lorsque la fonction bipasse variateur automatique est activée, cela déclenche le bipasse externe selon l’Illustration 20.

![](../_img/p0199-02.png){width=684px}

**Illustration 20: Drive Bypass**

Relever l’état dans le mot d’état élargi 2, bit numéro 24.

#### 24-10 Drive Bypass Function

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] Disabled</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Cette fonction permet de désactiver ou d’activer le bipasse variateur en mode incendie.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Disabled</td><td>Désactiver la fonction.</td></tr>
<tr><td>[2]</td><td>Enabled (Fire Mode only)</td><td>Si la temporisation expire avant que les tentatives de reset ne soient terminées, la fonction de bipasse déclenche un arrêt en cas d’alarmes critiques, de roue libre ou de temporisation du bipasse.</td></tr>
</table>
</div>

#### 24-11 Drive Bypass Delay Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 s</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–600 s)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Programmable par incréments de 1 s. Une fois la fonction de bipasse activée selon le réglage du paramètre 24-10 Drive Bypass Function, la temporisation de bipasse commence. Si plusieurs tentatives de redémarrage du variateur ont été définies, la temporisation continue lorsque le variateur essaie de redémarrer. Si le moteur redémarre pendant le délai de temporisation du bipasse, la temporisation est réinitialisée.

Si le moteur ne redémarre pas à la fin de la temporisation de bipasse, le relais de bipasse variateur, qui a été programmé pour le bipasse au paramètre 5-40 Function Relay, est activé.

<span id="page-200"></span>

Lorsqu’aucune tentative de redémarrage n’a été programmée, la temporisation fonctionne pendant la période prévue dans ce paramètre et active ensuite le relais de bipasse variateur, qui a été programmé pour le bipasse au paramètre 5-40 Function Relay.

## 4.18.3 24-9* Multi-Motor Funct.

Ce groupe de par. comporte des fonct. de détection des situations de charge insuffisante et surcharge dans applications multimoteurs.

#### 24-90 Missing Motor Function

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] Off</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Sélectionner l’action à effectuer si le courant du moteur descend sous la limite calculée comme une fonction de la fréquence de sortie. La fonction permet de détecter, par exemple, un moteur manquant dans des applications multimoteurs.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th></tr>
<tr><td>[0]*</td><td>Off</td></tr>
<tr><td>[1]</td><td>Warning</td></tr>
</table>
</div>

#### 24-91 Missing Motor Coefficient 1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.0000</td><td><strong>Type de paramètre :</strong></td><td>Plage (-10.0000–10.0000)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-4</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Int32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Saisir le coefficient cubique de la fonct. détection moteur manquant, multiplié par 1000.

#### 24-92 Missing Motor Coefficient 2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.0000</td><td><strong>Type de paramètre :</strong></td><td>Plage (-100.0000–100.0000)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-4</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Int32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Saisir le coefficient quadratique de la fonction de détection de moteur manquant, multiplié par 1000.

#### 24-93 Missing Motor Coefficient 3

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.0000</td><td><strong>Type de paramètre :</strong></td><td>Plage (-100.0000–100.0000)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-4</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Int32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Saisir le coefficient linéaire de la fonction de détection de moteur manquant.

#### 24-94 Missing Motor Coefficient 4

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.000</td><td><strong>Type de paramètre :</strong></td><td>Plage (-500.000–500.000)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-3</td></tr>
</table>
</div>

<span id="page-201"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Type de données :</strong></td><td>Int32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Saisir la constante de la fonction de détection de moteur manquant.

#### 24-95 Locked Rotor Function

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] Off</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Sélectionner l’action à effectuer si le courant du moteur est supérieur à la limite calculée comme une fonction de la fréquence de sortie. La fonction permet de détecter par exemple un rotor bloqué dans des applications multimoteurs.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th></tr>
<tr><td>[0]*</td><td>Off</td></tr>
<tr><td>[1]</td><td>Warning</td></tr>
</table>
</div>

#### 24-96 Locked Rotor Coefficient 1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.0000</td><td><strong>Type de paramètre :</strong></td><td>Plage (-10.0000–10.0000)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-4</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Int32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Saisir le coefficient cubique de la fonct. détection rotor verrouillé, multiplié par 1000.

#### 24-97 Locked Rotor Coefficient 2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.0000</td><td><strong>Type de paramètre :</strong></td><td>Plage (-100.0000–100.0000)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-4</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Int32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Saisir le coefficient quadratique de la fonction de détection de rotor verrouillé, multiplié par 1000.

#### 24-98 Locked Rotor Coefficient 3

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.0000</td><td><strong>Type de paramètre :</strong></td><td>Plage (-100.0000–100.0000)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-4</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Int32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Saisir le coefficient linéaire de la fonction de détection de rotor verrouillé.

#### 24-99 Locked Rotor Coefficient 4

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.000</td><td><strong>Type de paramètre :</strong></td><td>Plage (-500.000–500.000)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-3</td></tr>
</table>
</div>

<span id="page-202"></span>

**Type de données :** Int32 **Changement pendant** Vrai **l’exploitation :**

Saisir la constante de la fonction de détection de rotor verrouillé.
