# 6.15.4 13-1* RS Flip Flops

Les bascules Reset-Set maintiennent le signal jusqu’à la prochaine mise sous tension ou hors tension.

|Paramètre 13-15|11|
|---|---|
|Basc.RS Opérande S|959.|
|Paramètre 13-16|e30bb|
|Basc.RS Opérande R||

**Illustration 65: Bascules Reset-Set**

<span id="page-308"></span>

Deux paramètres sont utilisés et la sortie peut servir dans les règles logiques et en tant qu’événement.

![](../../_img/p0308-02.png){width=682px}

**Illustration 66: Sorties bascules**

Les deux opérateurs peuvent être sélectionnés parmi une longue liste. Dans ce cas particulier, la même entrée digitale peut servir pour Set et Reset, ainsi cette même entrée sert de démarrage/arrêt. Les réglages suivants peuvent être utilisés pour configurer la même entrée digitale (par exemple DI32) en tant que démarrage/arrêt.

**Tableau 40: Opérateurs**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Paramètre</strong></th><th><strong>Réglage</strong></th><th><strong>Remarques</strong></th></tr>
<tr><td>Paramètre 13-00 Mode contr. log avancé</td><td>[1] Actif</td><td>–</td></tr>
<tr><td>Paramètre 13-01 Événement de démarrage [0]</td><td>Vrai</td><td>–</td></tr>
<tr><td>Paramètre 13-02 Événement d’arrêt [0]</td><td>Faux</td><td>–</td></tr>
<tr><td colspan="3"></td></tr>
<tr><td>Paramètre 13-40 Règle de Logique Booléenne 1 [0]</td><td>[37] Entrée dig. DI32</td><td>–</td></tr>
<tr><td>Paramètre 13-42 Règle de Logique Booléenne 2 [0]</td><td>[2] En fonction</td><td>–</td></tr>
<tr><td>Paramètre 13-41 Opérateur de Règle Logique 1 [0]</td><td>[3] ET PAS</td><td>–</td></tr>
<tr><td colspan="3"></td></tr>
<tr><td>Paramètre 13-40 Règle de Logique Booléenne 1 [1]</td><td>[37] Entrée dig. DI32</td><td>–</td></tr>
<tr><td>Paramètre 13-42 Règle de Logique Booléenne 2 [1]</td><td>[2] En fonction</td><td>–</td></tr>
<tr><td>Paramètre 13-41 Opérateur de Règle Logique 1 [1]</td><td>[1] ET</td><td>–</td></tr>
<tr><td colspan="3"></td></tr>
<tr><td>Paramètre 13-15 RS-FF Operand S[0]</td><td>[26] Règle logique 0</td><td>Sortie du paramètre 13-41 Opérateur de Règle Logique 1 [0]</td></tr>
<tr><td>Paramètre 13-16 RS-FF Operand R [0]</td><td>[27] Règle logique 1</td><td>Sortie du paramètre 13-41 Opérateur de Règle Logique 1 [1]</td></tr>
<tr><td colspan="3"></td></tr>
<tr><td>Paramètre 13-51 Événement contr. log avancé [0]</td><td>[94] RS flip flop 0</td><td>Sortie du paramètre 13-15 RS-FF Operand S et du paramètre 13-16 RS-FF Operand R</td></tr>
<tr><td>Paramètre 13-52 Action contr. logique avancé [0]</td><td>[22] Fonctionne</td><td>–</td></tr>
<tr><td colspan="3"></td></tr>
</table>
</div>

<span id="page-309"></span>

**Tableau 40: Opérateurs -** (suite)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Paramètre</strong></th><th><strong>Réglage</strong></th><th><strong>Remarques</strong></th></tr>
<tr><td>Paramètre 13-51 Événement contr. log avancé [1]</td><td>[27] Règle logique 1</td><td>–</td></tr>
<tr><td>Paramètre 13-52 Action contr. logique avancé [1]</td><td>[24] Arrêt</td><td>–</td></tr>
</table>
</div>

## 13-15 RS-FF Operand S

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>–</td><td>Type de paramètre :</td><td>Option, tableau [10]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner l’entrée booléenne (vrai ou faux) pour désactiver le contrôleur logique avancé.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Faux</td><td>Saisir la valeur fixe faux dans la règle logique.</td></tr>
<tr><td>[1]</td><td>Vrai</td><td>Saisir la valeur fixe vrai dans la règle logique.</td></tr>
<tr><td>[2]</td><td>Fonctionne</td><td>Voir le groupe de paramètres 5-3* Sorties digitales pour plus d’informations.</td></tr>
<tr><td>[3]</td><td>Dans la gamme</td><td>Voir le groupe de paramètres 5-3* Sorties digitales pour plus d’informations.</td></tr>
<tr><td>[4]</td><td>Sur référence</td><td>Voir le groupe de paramètres 5-3* Sorties digitales pour plus d’informations.</td></tr>
<tr><td>[5]</td><td>Limite couple</td><td>Voir le groupe de paramètres 5-3* Sorties digitales pour plus d’informations.</td></tr>
<tr><td>[6]</td><td>Limite courant</td><td>Voir le groupe de paramètres 5-3* Sorties digitales pour plus d’informations.</td></tr>
<tr><td>[7]</td><td>Hors gamme courant</td><td>Voir le groupe de paramètres 5-3* Sorties digitales pour plus d’informations.</td></tr>
<tr><td>[8]</td><td>Iinf. basse</td><td>Voir le groupe de paramètres 5-3* Sorties digitales pour plus d’informations.</td></tr>
<tr><td>[9]</td><td>Isup. haute</td><td>Voir le groupe de paramètres 5-3* Sorties digitales pour plus d’informations.</td></tr>
<tr><td>[10]</td><td>Hors plage de vitesse</td><td></td></tr>
<tr><td>[11]</td><td>Vitesse inf. basse</td><td>Voir le groupe de paramètres 5-3* Sorties digitales pour plus d’informations.</td></tr>
<tr><td>[12]</td><td>Vitesse sup. haute</td><td>Voir le groupe de paramètres 5-3* Sorties digitales pour plus d’informations.</td></tr>
<tr><td>[13]</td><td>Hors gamme retour</td><td>Voir le groupe de paramètres 5-3* Sorties digitales pour plus d’informations.</td></tr>
<tr><td>[14]</td><td>Inf.retour bas</td><td>Voir le groupe de paramètres 5-3* Sorties digitales pour plus d’informations.</td></tr>
</table>
</div>

<span id="page-310"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[15]</td><td>Sup.retour haut</td><td>Voir le groupe de paramètres 5-3* Sorties digitales pour plus d’informations.</td></tr>
<tr><td>[16]</td><td>Avertis.thermiq.</td><td>Voir le groupe de paramètres 5-3* Sorties digitales pour plus d’informations.</td></tr>
<tr><td>[17]</td><td>Tens.sect.horsplage</td><td>Voir le groupe de paramètres 5-3* Sorties digitales pour plus d’informations.</td></tr>
<tr><td>[18]</td><td>Inversion</td><td>Voir le groupe de paramètres 5-3* Sorties digitales pour plus d’informations.</td></tr>
<tr><td>[19]</td><td>Avertissement</td><td>Voir le groupe de paramètres 5-3* Sorties digitales pour plus d’informations.</td></tr>
<tr><td>[20]</td><td>Alarme (arrêt)</td><td>Voir le groupe de paramètres 5-3* Sorties digitales pour plus d’informations.</td></tr>
<tr><td>[21]</td><td>Alarme (verrouillée)</td><td>Voir le groupe de paramètres 5-3* Sorties digitales pour plus d’informations.</td></tr>
<tr><td>[22]</td><td>Comparateur 0</td><td>Utiliser le résultat du comparateur 0 dans la règle logique.</td></tr>
<tr><td>[23]</td><td>Comparateur 1</td><td>Utiliser le résultat du comparateur 1 dans la règle logique.</td></tr>
<tr><td>[24]</td><td>Comparateur 2</td><td>Utiliser le résultat du comparateur 2 dans la règle logique.</td></tr>
<tr><td>[25]</td><td>Comparateur 3</td><td>Utiliser le résultat du comparateur 3 dans la règle logique.</td></tr>
<tr><td>[26]</td><td>Règle logique 0</td><td>Utiliser le résultat de la règle logique 0 dans la règle logique.</td></tr>
<tr><td>[27]</td><td>Règle logique 1</td><td>Utiliser le résultat de la règle logique 1 dans la règle logique.</td></tr>
<tr><td>[28]</td><td>Règle logique 2</td><td>Utiliser le résultat de la règle logique 2 dans la règle logique.</td></tr>
<tr><td>[29]</td><td>Règle logique 3</td><td>Utiliser le résultat de la règle logique 3 dans la règle logique.</td></tr>
<tr><td>[30]</td><td>Temporisation 0</td><td>Utiliser le résultat de la temporisation 0 dans la règle logique.</td></tr>
<tr><td>[31]</td><td>Temporisation 1</td><td>Utiliser le résultat de la temporisation 1 dans la règle logique.</td></tr>
<tr><td>[32]</td><td>Temporisation 2</td><td>Utiliser le résultat de la temporisation 2 dans la règle logique.</td></tr>
<tr><td>[33]</td><td>Entrée dig. DI18</td><td>Utiliser la valeur de DI18 dans la règle logique (haut = vrai).</td></tr>
<tr><td>[34]</td><td>Entrée dig. DI19</td><td>Utiliser la valeur de DI19 dans la règle logique (haut = vrai).</td></tr>
<tr><td>[35]</td><td>Entrée dig. DI27</td><td>Utiliser la valeur de DI27 dans la règle logique (haut = vrai).</td></tr>
<tr><td>[36]</td><td>Entrée dig. DI29</td><td>Utiliser la valeur de DI29 dans la règle logique (haut = vrai).</td></tr>
<tr><td>[37]</td><td>Entrée dig. DI32</td><td>Utiliser la valeur de DI32 dans la règle logique (haut = vrai).</td></tr>
<tr><td>[38]</td><td>Entrée dig. DI33</td><td>Utiliser la valeur de DI33 dans la règle logique (haut = vrai).</td></tr>
<tr><td>[39]</td><td>Commande de démarrage</td><td>Cet événement est vrai si le variateur est démarré (via une entrée digitale, un bus de terrain ou autre).</td></tr>
<tr><td>[40]</td><td>Variateur arrêté</td><td>Cet événement est vrai si le variateur est arrêté ou mis en roue libre (via une entrée digitale, un bus de terrain ou autre).</td></tr>
<tr><td>[41]</td><td>Reset arrêt</td><td>Cet événement est vrai si le variateur est arrêté (mais non verrouillé) et si la touche [Reset] est actionnée.</td></tr>
<tr><td>[42]</td><td>Arrêt reset auto</td><td>Cet événement est vrai si le variateur est arrêté (mais non verrouillé) et si une réinitialisation automatique est émise.</td></tr>
<tr><td>[43]</td><td>Touche OK</td><td>Cet événement est vrai si la touche [OK] est actionnée.</td></tr>
</table>
</div>

![](../../_img/p0310-02.png){width=701px}

<span id="page-311"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[44]</td><td>Touche Reset</td><td>Cet événement est vrai si la touche [Reset] est actionnée.</td></tr>
<tr><td>[45]</td><td>Touche gauche</td><td>Cet événement est vrai [◄]</td></tr>
<tr><td>[46]</td><td>Touche droite</td><td>[►]</td></tr>
<tr><td>[47]</td><td>Touche haut</td><td>[▲]</td></tr>
<tr><td>[48]</td><td>Touche bas</td><td>[▼]</td></tr>
<tr><td>[50]</td><td>Comparateur 4</td><td>Utiliser le résultat du comparateur 4 dans la règle logique.</td></tr>
<tr><td>[51]</td><td>Comparateur 5</td><td>Utiliser le résultat du comparateur 5 dans la règle logique.</td></tr>
<tr><td>[60]</td><td>Règle logique 4</td><td>Utiliser le résultat de la règle logique 4 dans la règle logique.</td></tr>
<tr><td>[61]</td><td>Règle logique 5</td><td>Utiliser le résultat de la règle logique 5 dans la règle logique.</td></tr>
<tr><td>[70]</td><td>Temporisation 3</td><td>La temporisation 3 du contrôleur logique avancé est dépassée.</td></tr>
<tr><td>[71]</td><td>Temporisation 4</td><td>La temporisation 4 du contrôleur logique avancé est dépassée.</td></tr>
<tr><td>[72]</td><td>Temporisation 5</td><td>La temporisation 5 du contrôleur logique avancé est dépassée.</td></tr>
<tr><td>[73]</td><td>Temporisation 6</td><td>La temporisation 6 du contrôleur logique avancé est dépassée.</td></tr>
<tr><td>[74]</td><td>Temporisation 7</td><td>La temporisation 7 du contrôleur logique avancé est dépassée.</td></tr>
<tr><td>[76]</td><td>Entrée digit. X30/2</td><td></td></tr>
<tr><td>[77]</td><td>Entrée digit. X30/3</td><td></td></tr>
<tr><td>[78]</td><td>Entrée digit. X30/4</td><td></td></tr>
<tr><td>[80]</td><td>Abs. de débit</td><td></td></tr>
<tr><td>[81]</td><td>Pompe à sec</td><td></td></tr>
<tr><td>[82]</td><td>Fin de courbe</td><td></td></tr>
<tr><td>[83]</td><td>Courroie cassée</td><td></td></tr>
<tr><td>[90]</td><td>Mode variateur ECB</td><td></td></tr>
<tr><td>[91]</td><td>Mode bipasse ECB</td><td></td></tr>
<tr><td>[92]</td><td>Mode test ECB</td><td></td></tr>
<tr><td>[93]</td><td>Mode incendie</td><td></td></tr>
<tr><td>[94]</td><td>RS Flipflop 0</td><td>Voir le groupe de paramètres 13-1* Comparateurs.</td></tr>
<tr><td>[95]</td><td>RS Flipflop 1</td><td>Voir le groupe de paramètres 13-1* Comparateurs.</td></tr>
<tr><td>[96]</td><td>RS Flipflop 2</td><td>Voir le groupe de paramètres 13-1* Comparateurs.</td></tr>
<tr><td>[97]</td><td>RS Flipflop 3</td><td>Voir le groupe de paramètres 13-1* Comparateurs.</td></tr>
<tr><td>[98]</td><td>RS Flipflop 4</td><td>Voir le groupe de paramètres 13-1* Comparateurs.</td></tr>
<tr><td>[99]</td><td>RS Flipflop 5</td><td>Voir le groupe de paramètres 13-1* Comparateurs.</td></tr>
<tr><td>[100]</td><td>RS Flipflop 6</td><td>Voir le groupe de paramètres 13-1* Comparateurs.</td></tr>
<tr><td>[101]</td><td>RS Flipflop 7</td><td>Voir le groupe de paramètres 13-1* Comparateurs.</td></tr>
<tr><td>[103]</td><td>Relais 1</td><td></td></tr>
<tr><td>[104]</td><td>Relais 2</td><td></td></tr>
<tr><td>[109]</td><td>Relais 7</td><td>X34/VLT® Relay Card MCB 105.</td></tr>
<tr><td>[110]</td><td>Relais 8</td><td>X34/VLT® Relay Card MCB 105.</td></tr>
</table>
</div>

<span id="page-312"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[111]</td><td>Relais 9</td><td>X34/VLT® Relay Card MCB 105.</td></tr>
<tr><td>[140]</td><td>ATEX ETR cur. warning</td><td>Disponible si le paramètre 1-90 Protect. thermique mot. est réglé sur [20] ATEX ETR ou [21] Advanced ETR. Si l’alarme 164, ATEX ETR cur.lim.alarm est active, la sortie est 1.</td></tr>
<tr><td>[141]</td><td>ATEX ETR cur. alarm</td><td>Disponible si le paramètre 1-90 Protect. thermique mot. est réglé sur [20] ATEX ETR ou [21] Advanced ETR. Si l’alarme 166, ATEX ETR freq.lim.alarm est active, la sortie est 1.</td></tr>
<tr><td>[142]</td><td>ATEX ETR freq. warning</td><td>Disponible si le paramètre 1-90 Protect. thermique mot. est réglé sur [20] ATEX ETR ou [21] Advanced ETR. Si l’avertissement 163 ATEX ETR cur.lim.warning est actif, la sortie est 1.</td></tr>
<tr><td>[143]</td><td>ATEX ETR freq. alarm</td><td>Disponible si le paramètre 1-90 Protect. thermique mot. est réglé sur [20] ATEX ETR ou [21] Advanced ETR. Si l’avertissement 165 ATEX ETR freq.lim.warning est actif, la sortie est 1.</td></tr>
<tr><td>[144]</td><td>Pressure 1 low</td><td></td></tr>
<tr><td>[145]</td><td>Pressure 2 low</td><td></td></tr>
<tr><td>[146]</td><td>Pressure 3 low</td><td></td></tr>
<tr><td>[147]</td><td>Pressure 4 low</td><td></td></tr>
<tr><td>[148]</td><td>Pressure 1 high</td><td></td></tr>
<tr><td>[149]</td><td>Pressure 2 high</td><td></td></tr>
<tr><td>[150]</td><td>Pressure 3 high</td><td></td></tr>
<tr><td>[151]</td><td>Pressure 4 high</td><td></td></tr>
<tr><td>[228]</td><td>Comparator 6</td><td>Utiliser le résultat du comparateur 6 dans la règle logique.</td></tr>
<tr><td>[229]</td><td>Comparator 7</td><td>Utiliser le résultat du comparateur 7 dans la règle logique.</td></tr>
<tr><td>[230]</td><td>Comparator 8</td><td>Utiliser le résultat du comparateur 8 dans la règle logique.</td></tr>
<tr><td>[231]</td><td>Comparator 9</td><td>Utiliser le résultat du comparateur 9 dans la règle logique.</td></tr>
<tr><td>[232]</td><td>Logic Rule 6</td><td>Utiliser le résultat de la règle logique 6 dans la règle logique.</td></tr>
<tr><td>[233]</td><td>Logic Rule 7</td><td>Utiliser le résultat de la règle logique 7 dans la règle logique.</td></tr>
<tr><td>[234]</td><td>Logic Rule 8</td><td>Utiliser le résultat de la règle logique 8 dans la règle logique.</td></tr>
<tr><td>[235]</td><td>Logic Rule 9</td><td>Utiliser le résultat de la règle logique 9 dans la règle logique.</td></tr>
<tr><td>[236]</td><td>SL time-out 8</td><td>La temporisation 8 du contrôleur logique avancé est dépassée.</td></tr>
<tr><td>[237]</td><td>SL time-out 9</td><td>La temporisation 9 du contrôleur logique avancé est dépassée.</td></tr>
<tr><td>[238]</td><td>RS Flipflop 8</td><td>Voir le groupe de paramètres 13-1* Comparateurs.</td></tr>
<tr><td>[239]</td><td>RS Flipflop 9</td><td>Voir le groupe de paramètres 13-1* Comparateurs.</td></tr>
<tr><td>[240]</td><td>Sortie digitale A</td><td></td></tr>
<tr><td>[241]</td><td>Sortie digitale B</td><td></td></tr>
<tr><td>[242]</td><td>Sortie digitale contr. logique avancé C</td><td></td></tr>
<tr><td>[243]</td><td>Sortie digitale contr. logique avancé D</td><td></td></tr>
<tr><td>[244]</td><td>Sortie digitale contr. logique avancé E</td><td></td></tr>
<tr><td>[245]</td><td>Sortie digitale contr. logique avancé F</td><td></td></tr>
</table>
</div>

![](../../_img/p0312-02.png){width=701px}

<span id="page-313"></span>

## 13-16 RS-FF Operand R

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>–</td><td>Type de paramètre :</td><td>Option, tableau [10]</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner l’entrée booléenne (vrai ou faux) pour désactiver le contrôleur logique avancé. Les entrées de l’opérande R ont priorité sur les entrées de l’opérande S.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Faux</td><td>Saisir la valeur fixe faux dans la règle logique.</td></tr>
<tr><td>[1]</td><td>Vrai</td><td>Saisir la valeur fixe vrai dans la règle logique.</td></tr>
<tr><td>[2]</td><td>Fonctionne</td><td>Voir le groupe de paramètres 5-3* Sorties digitales pour plus d’informations.</td></tr>
<tr><td>[3]</td><td>Dans la gamme</td><td>Voir le groupe de paramètres 5-3* Sorties digitales pour plus d’informations.</td></tr>
<tr><td>[4]</td><td>Sur référence</td><td>Voir le groupe de paramètres 5-3* Sorties digitales pour plus d’informations.</td></tr>
<tr><td>[5]</td><td>Limite couple</td><td>Voir le groupe de paramètres 5-3* Sorties digitales pour plus d’informations.</td></tr>
<tr><td>[6]</td><td>Limite courant</td><td>Voir le groupe de paramètres 5-3* Sorties digitales pour plus d’informations.</td></tr>
<tr><td>[7]</td><td>Hors gamme courant</td><td>Voir le groupe de paramètres 5-3* Sorties digitales pour plus d’informations.</td></tr>
<tr><td>[8]</td><td>Iinf. basse</td><td>Voir le groupe de paramètres 5-3* Sorties digitales pour plus d’informations.</td></tr>
<tr><td>[9]</td><td>Isup. haute</td><td>Voir le groupe de paramètres 5-3* Sorties digitales pour plus d’informations.</td></tr>
<tr><td>[10]</td><td>Hors plage de vitesse</td><td></td></tr>
<tr><td>[11]</td><td>Vitesse inf. basse</td><td>Voir le groupe de paramètres 5-3* Sorties digitales pour plus d’informations.</td></tr>
<tr><td>[12]</td><td>Vitesse sup. haute</td><td>Voir le groupe de paramètres 5-3* Sorties digitales pour plus d’informations.</td></tr>
<tr><td>[13]</td><td>Hors gamme retour</td><td>Voir le groupe de paramètres 5-3* Sorties digitales pour plus d’informations.</td></tr>
<tr><td>[14]</td><td>Inf.retour bas</td><td>Voir le groupe de paramètres 5-3* Sorties digitales pour plus d’informations.</td></tr>
<tr><td>[15]</td><td>Sup.retour haut</td><td>Voir le groupe de paramètres 5-3* Sorties digitales pour plus d’informations.</td></tr>
<tr><td>[16]</td><td>Avertis.thermiq.</td><td>Voir le groupe de paramètres 5-3* Sorties digitales pour plus d’informations.</td></tr>
<tr><td>[17]</td><td>Tens.sect.horsplage</td><td>Voir le groupe de paramètres 5-3* Sorties digitales pour plus d’informations.</td></tr>
</table>
</div>

<span id="page-314"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[18]</td><td>Inversion</td><td>Voir le groupe de paramètres 5-3* Sorties digitales pour plus d’informations.</td></tr>
<tr><td>[19]</td><td>Avertissement</td><td>Voir le groupe de paramètres 5-3* Sorties digitales pour plus d’informations.</td></tr>
<tr><td>[20]</td><td>Alarme (arrêt)</td><td>Voir le groupe de paramètres 5-3* Sorties digitales pour plus d’informations.</td></tr>
<tr><td>[21]</td><td>Alarme (verrouillée)</td><td>Voir le groupe de paramètres 5-3* Sorties digitales pour plus d’informations.</td></tr>
<tr><td>[22]</td><td>Comparateur 0</td><td>Utiliser le résultat du comparateur 0 dans la règle logique.</td></tr>
<tr><td>[23]</td><td>Comparateur 1</td><td>Utiliser le résultat du comparateur 1 dans la règle logique.</td></tr>
<tr><td>[24]</td><td>Comparateur 2</td><td>Utiliser le résultat du comparateur 2 dans la règle logique.</td></tr>
<tr><td>[25]</td><td>Comparateur 3</td><td>Utiliser le résultat du comparateur 3 dans la règle logique.</td></tr>
<tr><td>[26]</td><td>Règle logique 0</td><td>Utiliser le résultat de la règle logique 0 dans la règle logique.</td></tr>
<tr><td>[27]</td><td>Règle logique 1</td><td>Utiliser le résultat de la règle logique 1 dans la règle logique.</td></tr>
<tr><td>[28]</td><td>Règle logique 2</td><td>Utiliser le résultat de la règle logique 2 dans la règle logique.</td></tr>
<tr><td>[29]</td><td>Règle logique 3</td><td>Utiliser le résultat de la règle logique 3 dans la règle logique.</td></tr>
<tr><td>[30]</td><td>Temporisation 0</td><td>Utiliser le résultat de la temporisation 0 dans la règle logique.</td></tr>
<tr><td>[31]</td><td>Temporisation 1</td><td>Utiliser le résultat de la temporisation 1 dans la règle logique.</td></tr>
<tr><td>[32]</td><td>Temporisation 2</td><td>Utiliser le résultat de la temporisation 2 dans la règle logique.</td></tr>
<tr><td>[33]</td><td>Entrée dig. DI18</td><td>Utiliser la valeur de DI18 dans la règle logique (haut = vrai).</td></tr>
<tr><td>[34]</td><td>Entrée dig. DI19</td><td>Utiliser la valeur de DI19 dans la règle logique (haut = vrai).</td></tr>
<tr><td>[35]</td><td>Entrée dig. DI27</td><td>Utiliser la valeur de DI27 dans la règle logique (haut = vrai).</td></tr>
<tr><td>[36]</td><td>Entrée dig. DI29</td><td>Utiliser la valeur de DI29 dans la règle logique (haut = vrai).</td></tr>
<tr><td>[37]</td><td>Entrée dig. DI32</td><td>Utiliser la valeur de DI32 dans la règle logique (haut = vrai).</td></tr>
<tr><td>[38]</td><td>Entrée dig. DI33</td><td>Utiliser la valeur de DI33 dans la règle logique (haut = vrai).</td></tr>
<tr><td>[39]</td><td>Commande de démarrage</td><td>Cet événement est vrai si le variateur est démarré (via une entrée digitale, un bus de terrain ou autre).</td></tr>
<tr><td>[40]</td><td>Variateur arrêté</td><td>Cet événement est vrai si le variateur est arrêté ou mis en roue libre (via une entrée digitale, un bus de terrain ou autre).</td></tr>
<tr><td>[41]</td><td>Reset arrêt</td><td>Cet événement est vrai si le variateur est arrêté (mais non verrouillé) et si la touche [Reset] est actionnée.</td></tr>
<tr><td>[42]</td><td>Arrêt reset auto</td><td>Cet événement est vrai si le variateur est arrêté (mais non verrouillé) et si une réinitialisation automatique est émise.</td></tr>
<tr><td>[43]</td><td>Touche OK</td><td>Cet événement est vrai si la touche [OK] est actionnée.</td></tr>
<tr><td>[44]</td><td>Touche Reset</td><td>Cet événement est vrai si la touche [Reset] est actionnée.</td></tr>
<tr><td>[45]</td><td>Touche gauche</td><td>Cet événement est vrai [◄]</td></tr>
<tr><td>[46]</td><td>Touche droite</td><td>[►]</td></tr>
<tr><td>[47]</td><td>Touche haut</td><td>[▲]</td></tr>
<tr><td>[48]</td><td>Touche bas</td><td>[▼]</td></tr>
</table>
</div>

![](../../_img/p0314-02.png){width=701px}

<span id="page-315"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[50]</td><td>Comparateur 4</td><td>Utiliser le résultat du comparateur 4 dans la règle logique.</td></tr>
<tr><td>[51]</td><td>Comparateur 5</td><td>Utiliser le résultat du comparateur 5 dans la règle logique.</td></tr>
<tr><td>[60]</td><td>Règle logique 4</td><td>Utiliser le résultat de la règle logique 4 dans la règle logique.</td></tr>
<tr><td>[61]</td><td>Règle logique 5</td><td>Utiliser le résultat de la règle logique 5 dans la règle logique.</td></tr>
<tr><td>[70]</td><td>Temporisation 3</td><td>La temporisation 3 du contrôleur logique avancé est dépassée.</td></tr>
<tr><td>[71]</td><td>Temporisation 4</td><td>La temporisation 4 du contrôleur logique avancé est dépassée.</td></tr>
<tr><td>[72]</td><td>Temporisation 5</td><td>La temporisation 5 du contrôleur logique avancé est dépassée.</td></tr>
<tr><td>[73]</td><td>Temporisation 6</td><td>La temporisation 6 du contrôleur logique avancé est dépassée.</td></tr>
<tr><td>[74]</td><td>Temporisation 7</td><td>La temporisation 7 du contrôleur logique avancé est dépassée.</td></tr>
<tr><td>[76]</td><td>Entrée digit. X30/2</td><td></td></tr>
<tr><td>[77]</td><td>Entrée digit. X30/3</td><td></td></tr>
<tr><td>[78]</td><td>Entrée digit. X30/4</td><td></td></tr>
<tr><td>[80]</td><td>Abs. de débit</td><td></td></tr>
<tr><td>[81]</td><td>Pompe à sec</td><td></td></tr>
<tr><td>[82]</td><td>Fin de courbe</td><td></td></tr>
<tr><td>[83]</td><td>Courroie cassée</td><td></td></tr>
<tr><td>[90]</td><td>Mode variateur ECB</td><td></td></tr>
<tr><td>[91]</td><td>Mode bipasse ECB</td><td></td></tr>
<tr><td>[92]</td><td>Mode test ECB</td><td></td></tr>
<tr><td>[93]</td><td>Mode incendie</td><td></td></tr>
<tr><td>[94]</td><td>RS Flipflop 0</td><td>Voir le groupe de paramètres 13-1* Comparateurs.</td></tr>
<tr><td>[95]</td><td>RS Flipflop 1</td><td>Voir le groupe de paramètres 13-1* Comparateurs.</td></tr>
<tr><td>[96]</td><td>RS Flipflop 2</td><td>Voir le groupe de paramètres 13-1* Comparateurs.</td></tr>
<tr><td>[97]</td><td>RS Flipflop 3</td><td>Voir le groupe de paramètres 13-1* Comparateurs.</td></tr>
<tr><td>[98]</td><td>RS Flipflop 4</td><td>Voir le groupe de paramètres 13-1* Comparateurs.</td></tr>
<tr><td>[99]</td><td>RS Flipflop 5</td><td>Voir le groupe de paramètres 13-1* Comparateurs.</td></tr>
<tr><td>[100]</td><td>RS Flipflop 6</td><td>Voir le groupe de paramètres 13-1* Comparateurs.</td></tr>
<tr><td>[101]</td><td>RS Flipflop 7</td><td>Voir le groupe de paramètres 13-1* Comparateurs.</td></tr>
<tr><td>[103]</td><td>Relais 1</td><td></td></tr>
<tr><td>[104]</td><td>Relais 2</td><td></td></tr>
<tr><td>[109]</td><td>Relais 7</td><td>X34/VLT® Relay Card MCB 105.</td></tr>
<tr><td>[110]</td><td>Relais 8</td><td>X34/VLT® Relay Card MCB 105.</td></tr>
<tr><td>[111]</td><td>Relais 9</td><td>X34/VLT® Relay Card MCB 105.</td></tr>
<tr><td>[140]</td><td>ATEX ETR cur. warning</td><td>Disponible si le paramètre 1-90 Protect. thermique mot. est réglé sur [20] ATEX ETR ou [21] Advanced ETR. Si l’alarme 164, ATEX ETR cur.lim.alarm est active, la sortie est 1.</td></tr>
</table>
</div>

<span id="page-316"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[141]</td><td>ATEX ETR cur. alarm</td><td>Disponible si le paramètre 1-90 Protect. thermique mot. est réglé sur [20] ATEX ETR ou [21] Advanced ETR. Si l’alarme 166, ATEX ETR freq.lim.alarm est active, la sortie est 1.</td></tr>
<tr><td>[142]</td><td>ATEX ETR freq. warning</td><td>Disponible si le paramètre 1-90 Protect. thermique mot. est réglé sur [20] ATEX ETR ou [21] Advanced ETR. Si l’avertissement 163 ATEX ETR cur.lim.warning est actif, la sortie est 1.</td></tr>
<tr><td>[143]</td><td>ATEX ETR freq. alarm</td><td>Disponible si le paramètre 1-90 Protect. thermique mot. est réglé sur [20] ATEX ETR ou [21] Advanced ETR. Si l’avertissement 165 ATEX ETR freq.lim.warning est actif, la sortie est 1.</td></tr>
<tr><td>[144]</td><td>Pressure 1 low</td><td></td></tr>
<tr><td>[145]</td><td>Pressure 2 low</td><td></td></tr>
<tr><td>[146]</td><td>Pressure 3 low</td><td></td></tr>
<tr><td>[147]</td><td>Pressure 4 low</td><td></td></tr>
<tr><td>[148]</td><td>Pressure 1 high</td><td></td></tr>
<tr><td>[149]</td><td>Pressure 2 high</td><td></td></tr>
<tr><td>[150]</td><td>Pressure 3 high</td><td></td></tr>
<tr><td>[151]</td><td>Pressure 4 high</td><td></td></tr>
<tr><td>[228]</td><td>Comparator 6</td><td>Utiliser le résultat du comparateur 6 dans la règle logique.</td></tr>
<tr><td>[229]</td><td>Comparator 7</td><td>Utiliser le résultat du comparateur 7 dans la règle logique.</td></tr>
<tr><td>[230]</td><td>Comparator 8</td><td>Utiliser le résultat du comparateur 8 dans la règle logique.</td></tr>
<tr><td>[231]</td><td>Comparator 9</td><td>Utiliser le résultat du comparateur 9 dans la règle logique.</td></tr>
<tr><td>[232]</td><td>Logic Rule 6</td><td>Utiliser le résultat de la règle logique 6 dans la règle logique.</td></tr>
<tr><td>[233]</td><td>Logic Rule 7</td><td>Utiliser le résultat de la règle logique 7 dans la règle logique.</td></tr>
<tr><td>[234]</td><td>Logic Rule 8</td><td>Utiliser le résultat de la règle logique 8 dans la règle logique.</td></tr>
<tr><td>[235]</td><td>Logic Rule 9</td><td>Utiliser le résultat de la règle logique 9 dans la règle logique.</td></tr>
<tr><td>[236]</td><td>SL time-out 8</td><td>La temporisation 8 du contrôleur logique avancé est dépassée.</td></tr>
<tr><td>[237]</td><td>SL time-out 9</td><td>La temporisation 9 du contrôleur logique avancé est dépassée.</td></tr>
<tr><td>[238]</td><td>RS Flipflop 8</td><td>Voir le groupe de paramètres 13-1* Comparateurs.</td></tr>
<tr><td>[239]</td><td>RS Flipflop 9</td><td>Voir le groupe de paramètres 13-1* Comparateurs.</td></tr>
<tr><td>[240]</td><td>Sortie digitale A</td><td></td></tr>
<tr><td>[241]</td><td>Sortie digitale B</td><td></td></tr>
<tr><td>[242]</td><td>Sortie digitale contr. logique avancé C</td><td></td></tr>
<tr><td>[243]</td><td>Sortie digitale contr. logique avancé D</td><td></td></tr>
<tr><td>[244]</td><td>Sortie digitale contr. logique avancé E</td><td></td></tr>
<tr><td>[245]</td><td>Sortie digitale contr. logique avancé F</td><td></td></tr>
</table>
</div>

<span id="page-317"></span>
