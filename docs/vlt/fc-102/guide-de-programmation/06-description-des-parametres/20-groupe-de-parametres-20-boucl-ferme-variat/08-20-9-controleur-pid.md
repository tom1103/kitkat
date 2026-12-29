# 6.20.8 20-9* Contrôleur PID

Ce groupe de paramètres permet le réglage manuel du contrôleur du PID. En réglant les paramètres du contrôleur du PID, il est possible d’améliorer les performances de contrôle.

### 20-91 Anti-satur. PID

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[1] Actif</td><td>Type de paramètre :</td><td>Option</td></tr>
</table>
</div>

<span id="page-467"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

L’ option [1] Actif est activée automatiquement si l’une des options suivantes est sélectionnée dans le _groupe de paramètres 21-** Boucl.fermée ét._ : [0] Normal, _[X] PID étendu X activé_ .

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Inactif</td><td>L’intégrateur continue à changer de valeur, même après que la sortie a atteint un des extrêmes. Cela peut par la suite entraîner un retard de changement de la sortie du contrôleur.</td></tr>
<tr><td>[1]*</td><td>Actif</td><td>L’intégrateur est verrouillé si la sortie du contrôleur du PID intégré a atteint l’un des extrêmes (valeur min. ou max.) et n’est donc pas capable d’ajouter un autre changement à la valeur du paramètre de process contrôlé. Cela permet au contrôleur de répondre plus rapidement lorsqu’il peut à nouveau contrôler le système.</td></tr>
</table>
</div>

### 20-93 Gain proportionnel PID

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0,50</td><td>Type de paramètre :</td><td>Plage, 0=Inactif à 10</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Toujours définir la valeur requise pour le paramètre 20-14 Réf./retour maximum avant de régler les valeurs pour le contrôleur du PID au _groupe de paramètres 20-9* Contrôleur PID_ .

Le gain proportionnel indique le facteur d’amplification de l’erreur entre le signal de retour et la consigne. Si (erreur x gain) se déclenche avec une valeur égale à celle définie dans le paramètre 20-14 Réf./retour maximum, le contrôleur du PID essaie de modifier la fréquence de sortie égale à celle définie dans le paramètre 4-13 Vit.mot., limite supér. [tr/min]/paramètre 4-14 Vitesse moteur limite haute [Hz]. La fréquence de sortie est toutefois limitée par ce réglage.

Calculer l’intervalle proportionnel (erreur entraînant une variation en sortie dans une plage de 0 à 100 %) à l’aide de cette formule :

![](../../_img/p0467-11.png){width=196px}

### 20-94 Tps intégral PID

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>20 s</td><td>Type de paramètre :</td><td>Plage, 0,01 à 10000 s</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<span id="page-468"></span>

L’intégrateur accumule un gain à la sortie du contrôleur du PID tant qu’il y a un écart entre la référence/la consigne et les signaux de retour. Le gain est proportionnel à l’ampleur de l’écart. Cela garantit que l’écart (erreur) est proche de zéro. Si le temps d’intégration est réglé sur une valeur faible, le système réagit rapidement à tout écart. Une valeur trop faible risque toutefois d’affecter la stabilité de contrôle. La valeur définie correspond au temps nécessaire à l’intégrateur pour ajouter un gain égal à la valeur proportionnelle d’un écart donné. Si la valeur est réglée sur 10000, le contrôleur agit comme un contrôleur proportionnel pur avec une bande P fondée sur la valeur définie au paramètre 20-93 Gain proportionnel PID. En l’absence d’écart, la sortie du contrôleur proportionnel est égale à 0.

### 20-95 Temps de dérivée du PID

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 s</td><td>Type de paramètre :</td><td>Plage, 0=Inactif à 10 s</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Le différenciateur surveille la vitesse de modification du signal de retour. Si le signal de retour change rapidement, il ajuste la sortie du contrôleur du PID pour réduire la vitesse de modification du signal. Le contrôleur du PID répond rapidement si cette valeur est élevée. Toutefois, en cas de valeur trop importante, la fréquence de sortie du variateur peut devenir instable. Le temps de dérivée est utile dans les situations où une réponse extrêmement rapide du variateur et une commande très précise de la vitesse sont requises. Ce temps peut être difficile à régler pour obtenir un contrôle système correct. Il n’est pas fréquemment employé dans les applications HVAC. Par conséquent, il est préférable de laisser ce paramètre réglé sur 0 ou Inactif.

### 20-96 PID limit gain diff.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>5</td><td>Type de paramètre :</td><td>Plage, 1 à 50</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-1</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

La fonction différentielle d’un contrôleur du PID répond à la vitesse de modification du signal de retour. Résultat : un changement brusque du signal de retour peut entraîner une modification importante au niveau de la sortie du contrôleur du PID par la fonction différentielle. Ce paramètre limite l’effet maximum que la fonction différentielle du contrôleur du PID peut produire. Une valeur plus petite réduit l’effet maximum de la fonction différentielle. Ce paramètre est uniquement actif lorsque le paramètre 20-95 Temps de dérivée du PID n’est pas réglé sur Inactif (0 s).
