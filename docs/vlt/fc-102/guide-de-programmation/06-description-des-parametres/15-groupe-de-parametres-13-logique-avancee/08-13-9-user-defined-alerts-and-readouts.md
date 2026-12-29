# 6.15.8 13-9* User-defined Alerts and Readouts

Les paramètres de ce groupe permettent de configurer des déclencheurs spécifiques à l’application pour que le variateur effectue une action donnée, affiche l’état sur le LCP et le représente en conséquence dans le paramètre 13-97 Alert Alarm Word, le paramètre 13-98 Alert Warning Word, et le paramètre 13-99 Alert Status Word. Au paramètre 13-91 Alert Action, il est possible de sélectionner les fonctionnalités du variateur telles que _info only_ , _stop_ , _running to max_ , et _force drive to trip_ .

Utiliser les paramètres suivants pour configurer le variateur afin d’afficher un message et d’effectuer une action lorsqu’un événement spécifique se produit :

- Paramètre 13-90 Alert Trigger – l’événement qui déclenche l’action et le message définis par l’utilisateur.

- Paramètre 13-91 Alert Action – l’action que le variateur exécute lorsque l’événement défini au paramètre 13-90 Alert Trigger se produit.

- Paramètre 13-92 Alert Text – le texte que le variateur affiche à l’écran lorsque l’événement défini au paramètre 13-90 Alert Trigger se produit.

Envisager le cas suivant, par exemple : en présence d’un signal actif sur l’entrée digitale 32, le variateur affiche le message _Vanne 5 ouverte_ et décélère jusqu’à l’arrêt. Pour obtenir cette configuration, effectuer les réglages suivants :

- Paramètre 13-90 Alert Trigger = [37] Entrée dig. DI32.

- Paramètre 13-91 Alert Action = [5] Stop & warning.

- Paramètre 13-92 Alert Text = _Vanne 5 ouverte_ .

### Actions reflétées dans le paramètre 16-03 Mot état et les paramètres d’alerte

Lorsqu’une action contenant un arrêt est sélectionnée et déclenchée, le variateur s’arrête, le bit 3 du mot d’état de base est réglé et la valeur hexadécimale correspondante est affichée au paramètre 13-97 Alert Alarm Word.

L’alarme _User Alert_ est enregistrée comme valeur d’alarme = 124 au paramètre 15-30 Journal alarme : code, indice [0]-[9].

Lorsqu’une action contenant des info. d’avertissement est sélectionnée et déclenchée, le bit 7 du mot d’état de base est réglé et la valeur hexadécimale correspondante est affichée dans le paramètre 13-98 Alert Warning Word.

D’autres actions sélectionnées ne sont pas indiquées dans le mot d’état de base, mais la valeur hexadécimale correspondante est affichée au paramètre 13-99 Alert Status Word.

<span id="page-353"></span>

### Exemple de configuration d’entrées digitales comme déclencheurs, actions et affichages

Se reporter au tableau suivant pour comprendre les trois exemples de cette section.

**Tableau 41: Exemple de configuration des déclencheurs, actions et affichages**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID</strong></th><th><strong>Nom</strong></th><th><strong>Proc.1</strong></th></tr>
<tr><td>1390.0</td><td>Alert Trigger</td><td>[34] Entrée dig. DI19</td></tr>
<tr><td>1390.1</td><td>Alert Trigger</td><td>[37] Entrée dig. DI32</td></tr>
<tr><td>1390.2</td><td>Alert Trigger</td><td>[0] Faux</td></tr>
<tr><td>1390.3</td><td>Alert Trigger</td><td>[0] Faux</td></tr>
<tr><td>1390.4</td><td>Alert Trigger</td><td>[0] Faux</td></tr>
<tr><td>1390.5</td><td>Alert Trigger</td><td>[0] Faux</td></tr>
<tr><td>1390.6</td><td>Alert Trigger</td><td>[0] Faux</td></tr>
<tr><td>1390.7</td><td>Alert Trigger</td><td>[0] Faux</td></tr>
<tr><td>1390.8</td><td>Alert Trigger</td><td>[38] Entrée dig. DI33</td></tr>
<tr><td>1390.9</td><td>Alert Trigger</td><td>[0] Faux</td></tr>
<tr><td>1391.0</td><td>Alert Action</td><td>[0] Info</td></tr>
<tr><td>1391.1</td><td>Alert Action</td><td>[1] Avertissement</td></tr>
<tr><td>1391.2</td><td>Alert Action</td><td>[0] Info</td></tr>
<tr><td>1391.3</td><td>Alert Action</td><td>[0] Info</td></tr>
<tr><td>1391.4</td><td>Alert Action</td><td>[0] Info</td></tr>
<tr><td>1391.5</td><td>Alert Action</td><td>[0] Info</td></tr>
<tr><td>1391.6</td><td>Alert Action</td><td>[0] Info</td></tr>
<tr><td>1391.7</td><td>Alert Action</td><td>[0] Info</td></tr>
<tr><td>1391.8</td><td>Alert Action</td><td>[12] Arrêt</td></tr>
<tr><td>1391.9</td><td>Alert Action</td><td>[0] Info</td></tr>
<tr><td>1392.0</td><td>Alert Text</td><td>Dig In 19</td></tr>
<tr><td>1392.1</td><td>Alert Text</td><td>Dig In 32</td></tr>
<tr><td>1392.2</td><td>Alert Text</td><td>User Alert</td></tr>
<tr><td>1392.3</td><td>Alert Text</td><td>User Alert</td></tr>
<tr><td>1392.4</td><td>Alert Text</td><td>User Alert</td></tr>
<tr><td>1392.5</td><td>Alert Text</td><td>User Alert</td></tr>
<tr><td>1392.6</td><td>Alert Text</td><td>User Alert</td></tr>
<tr><td>1392.7</td><td>Alert Text</td><td>User Alert</td></tr>
<tr><td>1392.8</td><td>Alert Text</td><td>Dig In 33</td></tr>
<tr><td>1392.9</td><td>Alert Text</td><td>User Alert</td></tr>
</table>
</div>

**Exemple 1 :** Dans le paramètre 13-90 Alarm Trigger, indice [0], DI19 est sélectionné comme déclencheur. La valeur numérique est 0000 0001. L’action correspondante, Info, est définie au paramètre 13-91 Alert Action, indice [0] et est affichée sous forme de 1 hex. au paramètre 13-99 Alert Status Word.

<span id="page-354"></span>

**Exemple 2 :** Au paramètre 13-90 Alarm Trigger, indice [1], DI32 est sélectionné comme déclencheur. La valeur numérique est 0000 0010. L’action correspondante, Warning, est définie dans le paramètre 13-91 Alert Action, indice [1] et est affichée sous forme de 2 hex. dans le paramètre 13-98 Alert Warning Word.

**Exemple 3 :** Au paramètre 13-90 Alarm Trigger, indice [8], DI33 est sélectionné comme déclencheur. La valeur numérique est 0001 0000 0000. L’action correspondante, Trip, est définie au paramètre 13-91 Alert Action, indice [8] et est affichée sous forme de 100 hex. au paramètre 13-97 Alert Alarm Word.

Lorsque l’une des trois entrées digitales indiquées dans cet exemple est activée, le texte affiché sur le LCP est celui défini au paramètre 13-92 Alert Text, indices [0], [1] et [8].

**REMARQUE**

Le paramètre d’action d’un déclencheur actif ne peut pas être modifié. Par exemple, si DI19 est sélectionné comme déclencheur et que l’entrée est haute, l’action ne peut pas être modifiée de _Stop_ à _Jog_ .

### 13-90 Alert Trigger

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Faux</td><td>Type de paramètre :</td><td>Option, tableau [10]</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner l’événement qui déclenche l’action et le message définis par l’utilisateur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Faux</td><td></td></tr>
<tr><td>[1]</td><td>Vrai</td><td></td></tr>
<tr><td>[18]</td><td>Inversion</td><td></td></tr>
<tr><td>[22]</td><td>Comparateur 0</td><td></td></tr>
<tr><td>[23]</td><td>Comparateur 1</td><td></td></tr>
<tr><td>[24]</td><td>Comparateur 2</td><td></td></tr>
<tr><td>[25]</td><td>Comparateur 3</td><td></td></tr>
<tr><td>[26]</td><td>Règle logique 0</td><td></td></tr>
<tr><td>[27]</td><td>Règle logique 1</td><td></td></tr>
<tr><td>[28]</td><td>Règle logique 2</td><td></td></tr>
<tr><td>[29]</td><td>Règle logique 3</td><td></td></tr>
<tr><td>[30]</td><td>Temporisation 0</td><td></td></tr>
<tr><td>[31]</td><td>Temporisation 1</td><td></td></tr>
<tr><td>[32]</td><td>Temporisation 2</td><td></td></tr>
<tr><td>[33]</td><td>Entrée dig. DI18</td><td></td></tr>
<tr><td>[34]</td><td>Entrée dig. DI19</td><td></td></tr>
<tr><td>[35]</td><td>Entrée dig. DI27</td><td></td></tr>
<tr><td>[36]</td><td>Entrée dig. DI29</td><td></td></tr>
<tr><td>[37]</td><td>Entrée dig. DI32</td><td></td></tr>
<tr><td>[38]</td><td>Entrée dig. DI33</td><td></td></tr>
</table>
</div>

<span id="page-355"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[50]</td><td>Comparateur 4</td><td></td></tr>
<tr><td>[51]</td><td>Comparateur 5</td><td></td></tr>
<tr><td>[60]</td><td>Règle logique 4</td><td></td></tr>
<tr><td>[61]</td><td>Règle logique 5</td><td></td></tr>
<tr><td>[70]</td><td>Temporisation 3</td><td></td></tr>
<tr><td>[71]</td><td>Temporisation 4</td><td></td></tr>
<tr><td>[72]</td><td>Temporisation 5</td><td></td></tr>
<tr><td>[73]</td><td>Temporisation 6</td><td></td></tr>
<tr><td>[74]</td><td>Temporisation 7</td><td></td></tr>
<tr><td>[90]</td><td>Mode variateur ECB</td><td></td></tr>
<tr><td>[91]</td><td>Mode bipasse ECB</td><td></td></tr>
<tr><td>[94]</td><td>RS Flipflop 0</td><td></td></tr>
<tr><td>[95]</td><td>RS Flipflop 1</td><td></td></tr>
<tr><td>[96]</td><td>RS Flipflop 2</td><td></td></tr>
<tr><td>[97]</td><td>RS Flipflop 3</td><td></td></tr>
<tr><td>[98]</td><td>RS Flipflop 4</td><td></td></tr>
<tr><td>[99]</td><td>RS Flipflop 5</td><td></td></tr>
<tr><td>[100]</td><td>RS Flipflop 6</td><td></td></tr>
<tr><td>[101]</td><td>RS Flipflop 7</td><td></td></tr>
<tr><td>[144]</td><td>Pressure 1 low</td><td></td></tr>
<tr><td>[145]</td><td>Pressure 2 low</td><td></td></tr>
<tr><td>[146]</td><td>Pressure 3 low</td><td></td></tr>
<tr><td>[147]</td><td>Pressure 4 low</td><td></td></tr>
<tr><td>[148]</td><td>Pressure 1 high</td><td></td></tr>
<tr><td>[149]</td><td>Pressure 2 high</td><td></td></tr>
<tr><td>[150]</td><td>Pressure 3 high</td><td></td></tr>
<tr><td>[151]</td><td>Pressure 4 high</td><td></td></tr>
<tr><td>[228]</td><td>Comparator 6</td><td></td></tr>
<tr><td>[229]</td><td>Comparator 7</td><td></td></tr>
<tr><td>[230]</td><td>Comparator 8</td><td></td></tr>
<tr><td>[231]</td><td>Comparator 9</td><td></td></tr>
<tr><td>[232]</td><td>Logic Rule 6</td><td></td></tr>
<tr><td>[233]</td><td>Logic Rule 7</td><td></td></tr>
<tr><td>[234]</td><td>Logic Rule 8</td><td></td></tr>
<tr><td>[235]</td><td>Logic Rule 9</td><td></td></tr>
<tr><td>[236]</td><td>SL time-out 8</td><td></td></tr>
<tr><td>[237]</td><td>SL time-out 9</td><td></td></tr>
</table>
</div>

<span id="page-356"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[238]</td><td>RS Flipflop 8</td><td></td></tr>
<tr><td>[239]</td><td>RS Flipflop 9</td><td></td></tr>
</table>
</div>

### 13-91 Alert Action

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Info</td><td>Type de paramètre :</td><td>Option, tableau [10]</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Pour des raisons de sécurité, ce paramètre ne peut pas être modifié en cas d’alarme active.

Sélectionner l’action que le variateur exécute lorsque l’événement défini au paramètre 13-90 Alert Trigger se produit.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Info</td><td></td></tr>
<tr><td>[1]</td><td>Avertissement</td><td></td></tr>
<tr><td>[2]</td><td>Gel sortie</td><td></td></tr>
<tr><td>[3]</td><td>Freeze output &amp; warn</td><td></td></tr>
<tr><td>[4]</td><td>Arrêt</td><td></td></tr>
<tr><td>[5]</td><td>Stop &amp; warning</td><td></td></tr>
<tr><td>[6]</td><td>Jogging</td><td></td></tr>
<tr><td>[7]</td><td>Jogging &amp; warning</td><td></td></tr>
<tr><td>[8]</td><td>Max speed</td><td></td></tr>
<tr><td>[9]</td><td>Max speed &amp; warn</td><td></td></tr>
<tr><td>[10]</td><td>Arrêt et alarme</td><td></td></tr>
<tr><td>[11]</td><td>Stop and trip w manual reset</td><td></td></tr>
<tr><td>[12]</td><td>Arrêt</td><td></td></tr>
<tr><td>[13]</td><td>Trip w manual reset</td><td></td></tr>
<tr><td>[14]</td><td>Alarme verr.</td><td></td></tr>
</table>
</div>

### 13-92 Alert Text

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 20, tableau [10]</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr[20]</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir le texte que le variateur affiche à l’écran lorsque l’événement défini au paramètre 13-90 Alert Trigger se produit.

<span id="page-357"></span>

### 13-97 Alert Alarm Word

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 3FF hex</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Affiche le mot d’alarme d’une alarme définie par l’utilisateur en code hexadécimal.

### 13-98 Alert Warning Word

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 3FF hex</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Affiche le mot d’avertissement d’une alarme définie par l’utilisateur en code hexadécimal.

### 13-99 Alert Status Word

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 3FF hex</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Affiche le mot d’état d’une alarme définie par l’utilisateur en code hexadécimal.
