# 6.15.3 13-1* Comparateurs

Les comparateurs sont utilisés pour comparer des variables continues, comme la fréquence de sortie, le courant de sortie et l’entrée analogique, à des valeurs prédéfinies fixes.

|Par. 13-10<br>Opérande comparateur|Par. 13-11<br>Opérateur comparateur<br>=|e30bb672.10|
|---|---|---|
|Par. 13-12|VRAI plus long que.||
|Valeur comparateur|. . .<br>. . .||

**Illustration 64: Comparateurs**

<span id="page-301"></span>

Les valeurs digitales sont comparées à des valeurs de temps fixes. Voir l’explication au paramètre 13-10 Opérande comparateur. Les comparateurs sont évalués une fois par intervalle de balayage. Utiliser le résultat (vrai ou faux) directement. Tous les paramètres de ce groupe sont des paramètres de tableau avec un indice de 0 à 9. Choisir l’indice 0 pour programmer le comparateur 0, l’indice 1 pour programmer le comparateur 1, etc.

## 13-10 Opérande comparateur

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>–</td><td>Type de paramètre :</td><td>Option, tableau [10]</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Les options [1] Référence % à [31] Compteur B sont des variables qui sont comparées en fonction de leurs valeurs. Les options [50] FAUX à [186] Var.en mode auto. sont des valeurs digitales (vrai/faux) dont la comparaison s’appuie sur le temps pendant lequel elles sont réglées sur vrai ou faux. Voir le paramètre 13-11 Opérateur comparateur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>DÉSACTIVÉ</td><td>Le comparateur est désactivé.</td></tr>
<tr><td>[1]</td><td>Référence %</td><td>Référence distante résultante en %.</td></tr>
<tr><td>[2]</td><td>Retour</td><td>[Tr/min] ou [Hz], comme défini au paramètre 0-02 Unité vit. mot.</td></tr>
<tr><td>[3]</td><td>Vitesse du moteur</td><td>[Tr/min] ou [Hz], comme défini au paramètre 0-02 Unité vit. mot.</td></tr>
<tr><td>[4]</td><td>Courant du moteur</td><td></td></tr>
<tr><td>[5]</td><td>Couple moteur</td><td></td></tr>
<tr><td>[6]</td><td>Puissance moteur</td><td></td></tr>
<tr><td>[7]</td><td>Tension du moteur</td><td></td></tr>
<tr><td>[8]</td><td>Tension du bus CC</td><td></td></tr>
<tr><td>[9]</td><td>Thermique moteur</td><td>La valeur est indiquée en %.</td></tr>
<tr><td>[10]</td><td>Thermique VLT</td><td>La valeur est indiquée en %.</td></tr>
<tr><td>[11]</td><td>Tempér. radiateur</td><td>La valeur est indiquée en %.</td></tr>
<tr><td>[12]</td><td>Entrée ANA AI53</td><td>La valeur est indiquée en %.</td></tr>
<tr><td>[13]</td><td>Entrée ANA AI54</td><td>La valeur est indiquée en %.</td></tr>
<tr><td>[14]</td><td>Entrée ANA AIF B10</td><td>AIF B10 correspond à une alimenation 10 V interne.</td></tr>
<tr><td>[15]</td><td>Entrée ANA AIS 24V</td><td>AIS 24V correspond à une alimentation en mode de commutation 24 V.</td></tr>
<tr><td>[17]</td><td>Entrée ANA AICCT</td><td>La valeur est en [°]. AICCT correspond à la température de la carte de commande.</td></tr>
<tr><td>[18]</td><td>Entrée impuls FI29</td><td>La valeur est indiquée en %.</td></tr>
<tr><td>[19]</td><td>Entrée impuls FI33</td><td>La valeur est indiquée en %.</td></tr>
</table>
</div>

<span id="page-302"></span>

- **Option Nom Description** [20] Numéro alarme Affiche le numéro de l’alarme actuelle. **REMARQUE**

- Avec cette sélection, il est impossible d’utiliser < et > comme opérateurs de comparateur. **REMARQUE**

- Plusieurs alarmes/avertissements peuvent être présents en même temps. Étant donné que les numéros d’alarme/ d’avertissement ne sont pas regroupés dans un ordre prédéfini, la définition d’une plage n’est pas pertinente.

- [21] N° avertiss. Affiche le numéro de l’avertissement actuel. **REMARQUE**

- Avec cette sélection, il est impossible d’utiliser < et > comme opérateurs de comparateur. **REMARQUE**

- Plusieurs alarmes/avertissements peuvent être présents en même temps. Étant donné que les numéros d’alarme/ d’avertissement ne sont pas regroupés dans un ordre prédéfini, la définition d’une plage n’est pas pertinente.

- [22] Entrée ANA X30/11 [23] Entrée ANA X30/12 [24] Sensorless flow [25] Sensorless pressure [29] Number of pump running [30] Compteur A [31] Compteur B [34] Entrée ANA X48/2 [35] Temp input X48/4 [36] Temp input X48/7 [37] Temp input X48/10 [40] Entrée ANA X42/1 [41] Entrée ANA X42/3 [42] Entrée ANA X42/5 [43] Entrée ANA X49/1 [44] Entrée ANA X49/3 [45] Entrée ANA X49/5

![](../../_img/p0302-02.png){width=701px}

<span id="page-303"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[50]</td><td>FAUX</td><td>À utiliser pour saisir la valeur fixe Faux dans le comparateur.</td></tr>
<tr><td>[51]</td><td>VRAI</td><td>À utiliser pour saisir Vrai dans le comparateur.</td></tr>
<tr><td>[52]</td><td>Comm.prete</td><td>La carte de commande reçoit la tension d’alimentation.</td></tr>
<tr><td>[53]</td><td>Variateur prêt</td><td>Le variateur est prêt à fonctionner et applique un signal à la carte de commande.</td></tr>
<tr><td>[54]</td><td>Fonctionne</td><td>Le moteur fonctionne.</td></tr>
<tr><td>[55]</td><td>Inversion</td><td>La sortie est active lorsque le variateur fonctionne dans le sens antihoraire (produit logique des bits d’état fonct. ET inversé).</td></tr>
<tr><td>[56]</td><td>Dans la gamme</td><td>Le moteur fonctionne dans les plages de courant et de vitesse programmées, définies du paramètre 4-50 Avertis. courant bas au paramètre 4-53 Avertis. vitesse haute.</td></tr>
<tr><td>[60]</td><td>Sur référence</td><td>Le moteur fonctionne à la vitesse de référence.</td></tr>
<tr><td>[61]</td><td>Inf. réf., bas</td><td>Le moteur fonctionne à une référence inférieure à la valeur du paramètre 4-54 Avertis. référence basse.</td></tr>
<tr><td>[62]</td><td>Sup. réf., haut</td><td>Le moteur fonctionne à une référence supérieure à la valeur du paramètre 4-55 Avertis. référence haute.</td></tr>
<tr><td>[65]</td><td>Limite couple</td><td>Le couple dépasse la valeur du paramètre 4-16 Mode moteur limite couple ou du paramètre 4-17 Mode générateur limite couple.</td></tr>
<tr><td>[66]</td><td>Limite courant</td><td>Le courant du moteur est supérieur à la valeur du paramètre 4-18 Limite courant.</td></tr>
<tr><td>[67]</td><td>Hors gamme courant</td><td>Le courant du moteur n’est pas dans la plage définie dans le paramètre 4-18 Limite courant.</td></tr>
<tr><td>[68]</td><td>I inf. basse</td><td>Le courant du moteur est inférieur à la valeur définie au paramètre 4-50 Avertis. courant bas.</td></tr>
<tr><td>[69]</td><td>I sup. haute</td><td>Le courant du moteur est supérieur à la valeur définie au paramètre 4-51 Avertis. courant haut.</td></tr>
<tr><td>[70]</td><td>Hors plage de vitesse</td><td>La vitesse n’est pas dans la plage définie au paramètre 4-52 Avertis. vitesse basse et au paramètre 4-53 Avertis. vitesse haute.</td></tr>
<tr><td>[71]</td><td>Vitesse inf. basse</td><td>La fréquence de sortie est inférieure à la valeur définie au paramètre 4-52 Avertis. vitesse basse.</td></tr>
<tr><td>[72]</td><td>Vitesse sup. haute</td><td>La fréquence de sortie est supérieure à la valeur définie au paramètre 4-53 Avertis. vitesse haute.</td></tr>
<tr><td>[75]</td><td>Hors gamme retour</td><td>Le signal de retour n’est pas dans la plage définie au paramètre 4-56 Avertis.retour bas et au paramètre 4-57 Avertis.retour haut.</td></tr>
<tr><td>[76]</td><td>Inf.retour bas</td><td>Le signal de retour est inférieur à la limite définie au paramètre 4-56 Avertis.retour bas.</td></tr>
<tr><td>[77]</td><td>Sup.retour haut</td><td>Le signal de retour dépasse la limite définie au paramètre 4-57 Avertis.retour haut.</td></tr>
<tr><td>[80]</td><td>Avertis.thermiq.</td><td>Cet opérande devient vrai lorsque le variateur détecte un avertissement thermique, par exemple lorsque la limite de température est dépassée dans le moteur, le variateur, la résistance de freinage ou la thermistance.</td></tr>
</table>
</div>

<span id="page-304"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[82]</td><td>Tens.sect.horsplage</td><td>La tension réseau n’est pas dans la plage de tension spécifiée.</td></tr>
<tr><td>[85]</td><td>Avertissement</td><td>Si un avertissement est déclenché, cet opérande obtient le numéro d’avertissement.</td></tr>
<tr><td>[86]</td><td>Alarme (arrêt)</td><td>Une alarme d’arrêt est active.</td></tr>
<tr><td>[87]</td><td>Alarme (verrouillée)</td><td>Une alarme verrouillée est active.</td></tr>
<tr><td>[90]</td><td>Bus OK</td><td>Active un échange de données au niveau du port de communication série (absence de temporisation).</td></tr>
<tr><td>[91]</td><td>Limite couple &amp; arrêt</td><td>Le signal a le niveau logique 0 si le variateur, en limite de couple, a reçu un signal d’arrêt.</td></tr>
<tr><td>[92]</td><td>Défaut frein. (IGBT)</td><td>L’IGBT de freinage est court-circuité.</td></tr>
<tr><td>[93]</td><td>Ctrl frein mécanique</td><td>Le frein mécanique est actif.</td></tr>
<tr><td>[94]</td><td>Arrêt sécurité actif</td><td></td></tr>
<tr><td>[100]</td><td>Comparateur 0</td><td>Résultat du comparateur 0.</td></tr>
<tr><td>[101]</td><td>Comparateur 1</td><td>Résultat du comparateur 1.</td></tr>
<tr><td>[102]</td><td>Comparateur 2</td><td>Résultat du comparateur 2.</td></tr>
<tr><td>[103]</td><td>Comparateur 3</td><td>Résultat du comparateur 3.</td></tr>
<tr><td>[104]</td><td>Comparateur 4</td><td>Résultat du comparateur 4.</td></tr>
<tr><td>[105]</td><td>Comparateur 5</td><td>Résultat du comparateur 5.</td></tr>
<tr><td>[106]</td><td>Comparator 6</td><td>Résultat du comparateur 6.</td></tr>
<tr><td>[107]</td><td>Comparator 7</td><td>Résultat du comparateur 7.</td></tr>
<tr><td>[108]</td><td>Comparator 8</td><td>Résultat du comparateur 8.</td></tr>
<tr><td>[109]</td><td>Comparator 9</td><td>Résultat du comparateur 9.</td></tr>
<tr><td>[110]</td><td>Règle logique 0</td><td>Résultat de la règle logique 0.</td></tr>
<tr><td>[111]</td><td>Règle logique 1</td><td>Résultat de la règle logique 1.</td></tr>
<tr><td>[112]</td><td>Règle logique 2</td><td>Résultat de la règle logique 2.</td></tr>
<tr><td>[113]</td><td>Règle logique 3</td><td>Résultat de la règle logique 3.</td></tr>
<tr><td>[114]</td><td>Règle logique 4</td><td>Résultat de la règle logique 4.</td></tr>
<tr><td>[115]</td><td>Règle logique 5</td><td>Résultat de la règle logique 5.</td></tr>
<tr><td>[116]</td><td>Logic Rule 6</td><td>Résultat de la règle logique 6.</td></tr>
<tr><td>[117]</td><td>Logic Rule 7</td><td>Résultat de la règle logique 7.</td></tr>
<tr><td>[118]</td><td>Logic Rule 8</td><td>Résultat de la règle logique 8.</td></tr>
<tr><td>[119]</td><td>Logic Rule 9</td><td>Résultat de la règle logique 9.</td></tr>
<tr><td>[120]</td><td>Temporisation 0</td><td>Résultat de la temporisation SLC 0.</td></tr>
<tr><td>[121]</td><td>Temporisation 1</td><td>Résultat de la temporisation SLC 1.</td></tr>
<tr><td>[122]</td><td>Temporisation 2</td><td>Résultat de la temporisation SLC 2.</td></tr>
<tr><td>[123]</td><td>Temporisation 3</td><td>Résultat de la temporisation SLC 3.</td></tr>
<tr><td>[124]</td><td>Temporisation 4</td><td>Résultat de la temporisation SLC 4.</td></tr>
<tr><td>[125]</td><td>Temporisation 5</td><td>Résultat de la temporisation SLC 5.</td></tr>
</table>
</div>

<span id="page-305"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[126]</td><td>Temporisation 6</td><td>Résultat de la temporisation SLC 6.</td></tr>
<tr><td>[127]</td><td>Temporisation 7</td><td>Résultat de la temporisation SLC 7.</td></tr>
<tr><td>[128]</td><td>SL time-out 8</td><td>Résultat de la temporisation SLC 8.</td></tr>
<tr><td>[129]</td><td>SL time-out 9</td><td>Résultat de la temporisation SLC 9.</td></tr>
<tr><td>[130]</td><td>Entrée dig. DI18</td><td>Entrée digitale 18 (haut = vrai).</td></tr>
<tr><td>[131]</td><td>Entrée dig. DI19</td><td>Entrée digitale 19 (haut = vrai).</td></tr>
<tr><td>[132]</td><td>Entrée dig. DI27</td><td>Entrée digitale 27 (haut = vrai).</td></tr>
<tr><td>[133]</td><td>Entrée dig. DI29</td><td>Entrée digitale 29 (haut = vrai).</td></tr>
<tr><td>[134]</td><td>Entrée dig. DI32</td><td>Entrée digitale 32 (haut = vrai).</td></tr>
<tr><td>[135]</td><td>Entrée dig. DI33</td><td>Entrée digitale 33 (haut = vrai).</td></tr>
<tr><td>[136]</td><td>RS Flipflop 0</td><td></td></tr>
<tr><td>[137]</td><td>RS Flipflop 1</td><td></td></tr>
<tr><td>[138]</td><td>RS Flipflop 2</td><td></td></tr>
<tr><td>[139]</td><td>RS Flipflop 3</td><td></td></tr>
<tr><td>[140]</td><td>RS Flipflop 4</td><td></td></tr>
<tr><td>[141]</td><td>RS Flipflop 5</td><td></td></tr>
<tr><td>[142]</td><td>RS Flipflop 6</td><td></td></tr>
<tr><td>[143]</td><td>RS Flipflop 7</td><td></td></tr>
<tr><td>[144]</td><td>RS Flipflop 8</td><td></td></tr>
<tr><td>[145]</td><td>RS Flipflop 9</td><td></td></tr>
<tr><td>[150]</td><td>Sortie digitale A</td><td>Utiliser le résultat de la sortie A du SLC.</td></tr>
<tr><td>[151]</td><td>Sortie digitale B</td><td>Utiliser le résultat de la sortie B du SLC.</td></tr>
<tr><td>[152]</td><td>Sortie digitale contr. logique avancé C</td><td>Utiliser le résultat de la sortie C du SLC.</td></tr>
<tr><td>[153]</td><td>Sortie digitale contr. logique avancé D</td><td>Utiliser le résultat de la sortie D du SLC.</td></tr>
<tr><td>[154]</td><td>Sortie digitale contr. logique avancé E</td><td>Utiliser le résultat de la sortie E du SLC.</td></tr>
<tr><td>[155]</td><td>Sortie digitale contr. logique avancé F</td><td>Utiliser le résultat de la sortie F du SLC.</td></tr>
<tr><td>[160]</td><td>Relais 1</td><td>Le relais 1 est actif.</td></tr>
<tr><td>[161]</td><td>Relais 2</td><td>Le relais 2 est actif.</td></tr>
<tr><td>[180]</td><td>Référence locale act.</td><td>Actif lorsque le paramètre 3-13 Type référence est réglé sur [2] Local ou lorsque le paramètre 3-13 Type référence est réglé sur [0] Mode hand/auto alors que le LCP est en mode Hand on.</td></tr>
<tr><td>[181]</td><td>Réf.dist.active</td><td>Actif lorsque le paramètre 3-13 Type référence est réglé sur [1]<br>A distance ou [0] Mode hand/auto alors que le LCP est en mode Auto on.</td></tr>
<tr><td>[182]</td><td>Commande de démarrage</td><td>Active lorsqu’il existe une commande de démarrage active et qu’aucune commande d’arrêt n’est active.</td></tr>
<tr><td>[183]</td><td>Variateur arrêté</td><td>Une commande d’arrêt (jogging, arrêt, arrêt rapide, roue libre) est émise. Elle ne provient pas du SLC lui-même.</td></tr>
</table>
</div>

![](../../_img/p0305-02.png){width=720px}

<span id="page-306"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[185]</td><td>Var.en mode manu.</td><td>Actif lorsque le variateur est en mode Hand on.</td></tr>
<tr><td>[186]</td><td>Var.en mode auto.</td><td>Actif lorsque le variateur est en mode Auto on.</td></tr>
<tr><td>[187]</td><td>Ordre démar. émis</td><td></td></tr>
<tr><td>[190]</td><td>Entrée digit. X30/2</td><td></td></tr>
<tr><td>[191]</td><td>Entrée digit. X30/3</td><td></td></tr>
<tr><td>[192]</td><td>Entrée digit. X30/4</td><td></td></tr>
<tr><td>[205]</td><td>Abs. de débit</td><td></td></tr>
<tr><td>[206]</td><td>Pompe à sec</td><td></td></tr>
<tr><td>[207]</td><td>Fin de courbe</td><td></td></tr>
<tr><td>[208]</td><td>Courroie cassée</td><td></td></tr>
<tr><td>[209]</td><td>Mode variateur ECB</td><td></td></tr>
<tr><td>[210]</td><td>Mode bipasse ECB</td><td></td></tr>
<tr><td>[211]</td><td>Mode test ECB</td><td></td></tr>
<tr><td>[212]</td><td>Mode incendie</td><td></td></tr>
<tr><td>[249]</td><td>Therm. sensor temp.</td><td></td></tr>
<tr><td>[250]</td><td>Pressure 3</td><td></td></tr>
<tr><td>[251]</td><td>Pressure 4</td><td></td></tr>
<tr><td>[252]</td><td>Pressure 1</td><td></td></tr>
<tr><td>[253]</td><td>Pressure 2</td><td></td></tr>
</table>
</div>

## 13-11 Opérateur comparateur

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>–</td><td>Type de paramètre :</td><td>Option, tableau [10]</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner l’opérateur à utiliser dans la comparaison. C’est un paramètre sous forme de tableau contenant les opérateurs des comparateurs 0 à 5.

<span id="page-307"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>&lt;</td><td><strong>REMARQUE</strong><br>Si [20] Numéro alarme ou [21] N° avertiss. est sélectionné<br>au paramètre 3-10 Comparator Operand, [0] &lt; ne peut pas être sélectionné dans ce paramètre.<br>Le résultat de l’évaluation est vrai si la variable sélectionnée<br>au paramètre 13-10 Opérande comparateur est inférieure à la valeur fixe du paramètre 13-12 Valeur comparateur. Le résultat de l’évaluation est faux si la variable sélectionnée au paramètre 13-10 Opérande comparateur est supérieure à la valeur fixe du paramètre 13-12 Valeur comparateur.</td></tr>
<tr><td>[1]</td><td>≈ (égal)</td><td>Le résultat de l’évaluation est vrai si la variable sélectionnée au paramètre 13-10 Opérande comparateur est environ égale à la valeur fixe du paramètre 13-12 Valeur comparateur.</td></tr>
<tr><td>[2]</td><td>&gt;</td><td><strong>REMARQUE</strong><br>Si [20] Numéro alarme ou [21] N° avertiss. est sélectionné<br>au paramètre 3-10 Comparator Operand, [2] &gt; ne peut pas être sélectionné dans ce paramètre.<br>Logique inversée de l’option [0] &lt;.</td></tr>
<tr><td>[5]</td><td>VRAI plus long que..</td><td></td></tr>
<tr><td>[6]</td><td>FAUX plus long que..</td><td></td></tr>
<tr><td>[7]</td><td>VRAI plus court que..</td><td></td></tr>
<tr><td>[8]</td><td>FAUX plus court que..</td><td></td></tr>
</table>
</div>

## 13-12 Valeur comparateur

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, -10000,000 à 100000, tableau [10]</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir le « niveau de déclenchement » de la variable surveillée par ce comparateur. C’est un paramètre de tableau qui contient les valeurs de comparateur 0 à 9.
