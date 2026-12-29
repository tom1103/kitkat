# 6.15.6 13-4* Règles de Logique

Associer jusqu’à trois entrées booléennes (vrai ou faux) à partir des temporisations, comparateurs, entrées digitales, bits d’état et événements à l’aide des opérateurs logiques ET, OU, PAS. Sélectionner les entrées booléennes pour le calcul au paramètre 13-40 Règle de Logique Booléenne 1, au paramètre 13-42 Règle de Logique Booléenne 2 et au paramètre 13-44 Règle de Logique Booléenne 3. Définir les opérateurs utilisés pour associer de manière logique les entrées sélectionnées au paramètre 13-41 Opérateur de Règle Logique 1 et au paramètre 13-43 Opérateur de Règle Logique 2.

![](../../_img/p0317-08.png){width=682px}

### Illustration 67: Règles de Logique

## Priorité de calcul

Les résultats du paramètre 13-40 Règle de Logique Booléenne 1, du paramètre 13-41 Opérateur de Règle Logique 1 et du paramètre 13-42 Règle de Logique Booléenne 2 sont calculés en premier. Le résultat (vrai/faux) de ce calcul est associé aux réglages du paramètre 13-43 Logic Rule Operator 1 et du paramètre 13-44 Règle de Logique Booléenne 3. Cette combinaison de résultat et de paramètres donne le résultat final (vrai/faux) de la règle logique.

## 13-40 Règle de Logique Booléenne 1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>–</td><td>Type de paramètre :</td><td>Option, tableau [10]</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner la première entrée booléenne (VRAI ou FAUX) pour la règle logique sélectionnée. Voir le paramètre 13-01 Événement de démarrage et le paramètre 13-02 Événement d’arrêt pour plus d’informations.

<span id="page-318"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Faux</td><td></td></tr>
<tr><td>[1]</td><td>Vrai</td><td></td></tr>
<tr><td>[2]</td><td>Fonctionne</td><td></td></tr>
<tr><td>[3]</td><td>Dans la gamme</td><td></td></tr>
<tr><td>[4]</td><td>Sur référence</td><td></td></tr>
<tr><td>[5]</td><td>Limite couple</td><td></td></tr>
<tr><td>[6]</td><td>Limite courant</td><td></td></tr>
<tr><td>[7]</td><td>Hors gamme courant</td><td></td></tr>
<tr><td>[8]</td><td>I inf. basse</td><td></td></tr>
<tr><td>[9]</td><td>I sup. haute</td><td></td></tr>
<tr><td>[10]</td><td>Hors plage de vitesse</td><td></td></tr>
<tr><td>[11]</td><td>Vitesse inf. basse</td><td></td></tr>
<tr><td>[12]</td><td>Vitesse sup. haute</td><td></td></tr>
<tr><td>[13]</td><td>Hors gamme retour</td><td></td></tr>
<tr><td>[14]</td><td>Inf.retour bas</td><td></td></tr>
<tr><td>[15]</td><td>Sup.retour haut</td><td></td></tr>
<tr><td>[16]</td><td>Avertis.thermiq.</td><td></td></tr>
<tr><td>[17]</td><td>Tens.sect.horsplage</td><td></td></tr>
<tr><td>[18]</td><td>Inversion</td><td></td></tr>
<tr><td>[19]</td><td>Avertissement</td><td></td></tr>
<tr><td>[20]</td><td>Alarme (arrêt)</td><td></td></tr>
<tr><td>[21]</td><td>Alarme (verrouillée)</td><td></td></tr>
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
</table>
</div>

<span id="page-319"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[37]</td><td>Entrée dig. DI32</td><td></td></tr>
<tr><td>[38]</td><td>Entrée dig. DI33</td><td></td></tr>
<tr><td>[39]</td><td>Commande de démarrage</td><td></td></tr>
<tr><td>[40]</td><td>Variateur arrêté</td><td></td></tr>
<tr><td>[41]</td><td>Reset arrêt</td><td></td></tr>
<tr><td>[42]</td><td>Arrêt reset auto</td><td></td></tr>
<tr><td>[43]</td><td>Touche OK</td><td>La touche [OK] est actionnée. Uniquement disponible sur le LCP graphique.</td></tr>
<tr><td>[44]</td><td>Touche Reset</td><td>La touche [Reset] est actionnée. Uniquement disponible sur le LCP graphique.</td></tr>
<tr><td>[45]</td><td>Touche gauche</td><td>La touche [◄] est actionnée. Uniquement disponible sur le LCP graphique.</td></tr>
<tr><td>[46]</td><td>Touche droite</td><td>La touche [►] est actionnée. Uniquement disponible sur le LCP graphique.</td></tr>
<tr><td>[47]</td><td>Touche haut</td><td>La touche [▲] est actionnée. Uniquement disponible sur le LCP graphique.</td></tr>
<tr><td>[48]</td><td>Touche bas</td><td>La touche [▼] est actionnée. Uniquement disponible sur le LCP graphique.</td></tr>
<tr><td>[50]</td><td>Comparateur 4</td><td>Utiliser le résultat du comparateur 4.</td></tr>
<tr><td>[51]</td><td>Comparateur 5</td><td>Utiliser le résultat du comparateur 5.</td></tr>
<tr><td>[60]</td><td>Règle logique 4</td><td>Utiliser le résultat de la règle logique 4.</td></tr>
<tr><td>[61]</td><td>Règle logique 5</td><td>Utiliser le résultat de la règle logique 5.</td></tr>
<tr><td>[70]</td><td>Temporisation 3</td><td></td></tr>
<tr><td>[71]</td><td>Temporisation 4</td><td></td></tr>
<tr><td>[72]</td><td>Temporisation 5</td><td></td></tr>
<tr><td>[73]</td><td>Temporisation 6</td><td></td></tr>
<tr><td>[74]</td><td>Temporisation 7</td><td></td></tr>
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
</table>
</div>

![](../../_img/p0319-02.png){width=720px}

<span id="page-320"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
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
<tr><td>[228]</td><td>Comparator 6</td><td></td></tr>
<tr><td>[229]</td><td>Comparator 7</td><td></td></tr>
<tr><td>[230]</td><td>Comparator 8</td><td></td></tr>
<tr><td>[231]</td><td>Comparator 9</td><td></td></tr>
<tr><td>[232]</td><td>Logic Rule 6</td><td></td></tr>
<tr><td>[233]</td><td>Logic Rule 7</td><td></td></tr>
</table>
</div>

![](../../_img/p0320-02.png){width=701px}

<span id="page-321"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[234]</td><td>Logic Rule 8</td><td></td></tr>
<tr><td>[235]</td><td>Logic Rule 9</td><td></td></tr>
<tr><td>[236]</td><td>SL time-out 8</td><td></td></tr>
<tr><td>[237]</td><td>SL time-out 9</td><td></td></tr>
<tr><td>[238]</td><td>RS Flipflop 8</td><td></td></tr>
<tr><td>[239]</td><td>RS Flipflop 9</td><td></td></tr>
<tr><td>[240]</td><td>Sortie digitale A</td><td></td></tr>
<tr><td>[241]</td><td>Sortie digitale B</td><td></td></tr>
<tr><td>[242]</td><td>Sortie digitale contr. logique avancé C</td><td></td></tr>
<tr><td>[243]</td><td>Sortie digitale contr. logique avancé D</td><td></td></tr>
<tr><td>[244]</td><td>Sortie digitale contr. logique avancé E</td><td></td></tr>
<tr><td>[245]</td><td>Sortie digitale contr. logique avancé F</td><td></td></tr>
</table>
</div>

## 13-41 Opérateur de Règle Logique 1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>–</td><td>Type de paramètre :</td><td>Option, tableau [10]</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner le premier opérateur logique à utiliser sur les entrées booléennes à partir du paramètre 13-40 Règle de Logique Booléenne 1 et du paramètre 13-42 Règle de Logique Booléenne 2. Les numéros de paramètres entre crochets correspondent aux entrées booléennes des paramètres du _groupe de paramètres 13-** Logique avancée_ .

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>DÉSACTIVÉ</td><td>Ignore le<br>• Paramètre 13-42 Règle de Logique Booléenne 2.<br>• Paramètre 13-43 Opérateur de Règle Logique 2.<br>• Paramètre 13-44 Règle de Logique Booléenne 3.</td></tr>
<tr><td>[1]</td><td>ET</td><td>Évalue l’expression [13-40] ET [13-42].</td></tr>
<tr><td>[2]</td><td>OU</td><td>Évalue l’expression [13-40] OU [13-42].</td></tr>
<tr><td>[3]</td><td>ET NON</td><td>Évalue l’expression [13-40] ET PAS [13-42].</td></tr>
<tr><td>[4]</td><td>OU NON</td><td>Évalue l’expression [13-40] OU PAS [13-42].</td></tr>
<tr><td>[5]</td><td>NON ET</td><td>Évalue l’expression NON [13-40] ET [13-42].</td></tr>
<tr><td>[6]</td><td>NON OU</td><td>Évalue l’expression NON [13-40] OU [13-42].</td></tr>
<tr><td>[7]</td><td>NON ET NON</td><td>Évalue l’expression PAS [13-40] ET PAS [13-42].</td></tr>
<tr><td>[8]</td><td>NON OU NON</td><td>Évalue l’expression PAS [13-40] OU PAS [13-42].</td></tr>
</table>
</div>

## 13-42 Règle de Logique Booléenne 2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>–</td><td>Type de paramètre :</td><td>Option, tableau [10]</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>–</td></tr>
</table>
</div>

<span id="page-322"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner la deuxième entrée booléenne (vrai ou faux) pour la règle logique sélectionnée. Voir le paramètre 13-01 Événement de démarrage et le paramètre 13-02 Événement d’arrêt pour plus d’informations.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Faux</td><td></td></tr>
<tr><td>[1]</td><td>Vrai</td><td></td></tr>
<tr><td>[2]</td><td>Fonctionne</td><td></td></tr>
<tr><td>[3]</td><td>Dans la gamme</td><td></td></tr>
<tr><td>[4]</td><td>Sur référence</td><td></td></tr>
<tr><td>[5]</td><td>Limite couple</td><td></td></tr>
<tr><td>[6]</td><td>Limite courant</td><td></td></tr>
<tr><td>[7]</td><td>Hors gamme courant</td><td></td></tr>
<tr><td>[8]</td><td>I inf. basse</td><td></td></tr>
<tr><td>[9]</td><td>I sup. haute</td><td></td></tr>
<tr><td>[10]</td><td>Hors plage de vitesse</td><td></td></tr>
<tr><td>[11]</td><td>Vitesse inf. basse</td><td></td></tr>
<tr><td>[12]</td><td>Vitesse sup. haute</td><td></td></tr>
<tr><td>[13]</td><td>Hors gamme retour</td><td></td></tr>
<tr><td>[14]</td><td>Inf.retour bas</td><td></td></tr>
<tr><td>[15]</td><td>Sup.retour haut</td><td></td></tr>
<tr><td>[16]</td><td>Avertis.thermiq.</td><td></td></tr>
<tr><td>[17]</td><td>Tens.sect.horsplage</td><td></td></tr>
<tr><td>[18]</td><td>Inversion</td><td></td></tr>
<tr><td>[19]</td><td>Avertissement</td><td></td></tr>
<tr><td>[20]</td><td>Alarme (arrêt)</td><td></td></tr>
<tr><td>[21]</td><td>Alarme (verrouillée)</td><td></td></tr>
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
</table>
</div>

![](../../_img/p0322-04.png){width=701px}

<span id="page-323"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[32]</td><td>Temporisation 2</td><td></td></tr>
<tr><td>[33]</td><td>Entrée dig. DI18</td><td></td></tr>
<tr><td>[34]</td><td>Entrée dig. DI19</td><td></td></tr>
<tr><td>[35]</td><td>Entrée dig. DI27</td><td></td></tr>
<tr><td>[36]</td><td>Entrée dig. DI29</td><td></td></tr>
<tr><td>[37]</td><td>Entrée dig. DI32</td><td></td></tr>
<tr><td>[38]</td><td>Entrée dig. DI33</td><td></td></tr>
<tr><td>[39]</td><td>Commande de démarrage</td><td></td></tr>
<tr><td>[40]</td><td>Variateur arrêté</td><td></td></tr>
<tr><td>[41]</td><td>Reset arrêt</td><td></td></tr>
<tr><td>[42]</td><td>Arrêt reset auto</td><td></td></tr>
<tr><td>[43]</td><td>Touche OK</td><td>La touche [OK] est actionnée. Uniquement disponible sur le LCP graphique.</td></tr>
<tr><td>[44]</td><td>Touche Reset</td><td>La touche [Reset] est actionnée. Uniquement disponible sur le LCP graphique.</td></tr>
<tr><td>[45]</td><td>Touche gauche</td><td>La touche [◄] est actionnée. Uniquement disponible sur le LCP graphique.</td></tr>
<tr><td>[46]</td><td>Touche droite</td><td>La touche [►] est actionnée. Uniquement disponible sur le LCP graphique.</td></tr>
<tr><td>[47]</td><td>Touche haut</td><td>La touche [▲] est actionnée. Uniquement disponible sur le LCP graphique.</td></tr>
<tr><td>[48]</td><td>Touche bas</td><td>La touche [▼] est actionnée. Uniquement disponible sur le LCP graphique.</td></tr>
<tr><td>[50]</td><td>Comparateur 4</td><td>Utiliser le résultat du comparateur 4.</td></tr>
<tr><td>[51]</td><td>Comparateur 5</td><td>Utiliser le résultat du comparateur 5.</td></tr>
<tr><td>[60]</td><td>Règle logique 4</td><td>Utiliser le résultat de la règle logique 4.</td></tr>
<tr><td>[61]</td><td>Règle logique 5</td><td>Utiliser le résultat de la règle logique 5.</td></tr>
<tr><td>[70]</td><td>Temporisation 3</td><td></td></tr>
<tr><td>[71]</td><td>Temporisation 4</td><td></td></tr>
<tr><td>[72]</td><td>Temporisation 5</td><td></td></tr>
<tr><td>[73]</td><td>Temporisation 6</td><td></td></tr>
<tr><td>[74]</td><td>Temporisation 7</td><td></td></tr>
<tr><td>[76]</td><td>Entrée digit. X30/2</td><td></td></tr>
<tr><td>[77]</td><td>Entrée digit. X30/3</td><td></td></tr>
<tr><td>[78]</td><td>Entrée digit. X30/4</td><td></td></tr>
<tr><td>[80]</td><td>Abs. de débit</td><td></td></tr>
<tr><td>[81]</td><td>Pompe à sec</td><td></td></tr>
<tr><td>[82]</td><td>Fin de courbe</td><td></td></tr>
</table>
</div>

![](../../_img/p0323-02.png){width=720px}

<span id="page-324"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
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
<tr><td>[228]</td><td>Comparator 6</td><td></td></tr>
</table>
</div>

![](../../_img/p0324-02.png){width=701px}

<span id="page-325"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[229]</td><td>Comparator 7</td><td></td></tr>
<tr><td>[230]</td><td>Comparator 8</td><td></td></tr>
<tr><td>[231]</td><td>Comparator 9</td><td></td></tr>
<tr><td>[232]</td><td>Logic Rule 6</td><td></td></tr>
<tr><td>[233]</td><td>Logic Rule 7</td><td></td></tr>
<tr><td>[234]</td><td>Logic Rule 8</td><td></td></tr>
<tr><td>[235]</td><td>Logic Rule 9</td><td></td></tr>
<tr><td>[236]</td><td>SL time-out 8</td><td></td></tr>
<tr><td>[237]</td><td>SL time-out 9</td><td></td></tr>
<tr><td>[238]</td><td>RS Flipflop 8</td><td></td></tr>
<tr><td>[239]</td><td>RS Flipflop 9</td><td></td></tr>
<tr><td>[240]</td><td>Sortie digitale A</td><td></td></tr>
<tr><td>[241]</td><td>Sortie digitale B</td><td></td></tr>
<tr><td>[242]</td><td>Sortie digitale contr. logique avancé C</td><td></td></tr>
<tr><td>[243]</td><td>Sortie digitale contr. logique avancé D</td><td></td></tr>
<tr><td>[244]</td><td>Sortie digitale contr. logique avancé E</td><td></td></tr>
<tr><td>[245]</td><td>Sortie digitale contr. logique avancé F</td><td></td></tr>
</table>
</div>

## 13-43 Opérateur de Règle Logique 2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>–</td><td>Type de paramètre :</td><td>Option, tableau [10]</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner le deuxième opérateur logique à utiliser sur l’entrée booléenne calculée aux :

- Paramètre 13-40 Règle de Logique Booléenne 1.

- Paramètre 13-41 Opérateur de Règle Logique 1.

- Paramètre 13-42 Règle de Logique Booléenne 2.

[13-44] indique l’entrée booléenne du paramètre 13-44 Règle de Logique Booléenne 3. [13-40/13-42] indique l’entrée booléenne calculée aux :

- Paramètre 13-40 Règle de Logique Booléenne 1.

- Paramètre 13-41 Opérateur de Règle Logique 1.

- Paramètre 13-42 Règle de Logique Booléenne 2.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>DÉSACTIVÉ</td><td></td></tr>
<tr><td>[1]</td><td>ET</td><td></td></tr>
<tr><td>[2]</td><td>OU</td><td></td></tr>
<tr><td>[3]</td><td>ET NON</td><td></td></tr>
</table>
</div>

![](../../_img/p0325-13.png){width=720px}

<span id="page-326"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[4]</td><td>OU NON</td><td></td></tr>
<tr><td>[5]</td><td>NON ET</td><td></td></tr>
<tr><td>[6]</td><td>NON OU</td><td></td></tr>
<tr><td>[7]</td><td>NON ET NON</td><td></td></tr>
<tr><td>[8]</td><td>NON OU NON</td><td></td></tr>
</table>
</div>

## 13-44 Règle de Logique Booléenne 3

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>–</td><td>Type de paramètre :</td><td>Option, tableau [10]</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner la troisième entrée booléenne (vrai ou faux) pour la règle logique sélectionnée. Voir le paramètre 13-01 Événement de démarrage  et le paramètre 13-02 Événement d’arrêt pour plus d’informations.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Faux</td><td></td></tr>
<tr><td>[1]</td><td>Vrai</td><td></td></tr>
<tr><td>[2]</td><td>Fonctionne</td><td></td></tr>
<tr><td>[3]</td><td>Dans la gamme</td><td></td></tr>
<tr><td>[4]</td><td>Sur référence</td><td></td></tr>
<tr><td>[5]</td><td>Limite couple</td><td></td></tr>
<tr><td>[6]</td><td>Limite courant</td><td></td></tr>
<tr><td>[7]</td><td>Hors gamme courant</td><td></td></tr>
<tr><td>[8]</td><td>I inf. basse</td><td></td></tr>
<tr><td>[9]</td><td>I sup. haute</td><td></td></tr>
<tr><td>[10]</td><td>Hors plage de vitesse</td><td></td></tr>
<tr><td>[11]</td><td>Vitesse inf. basse</td><td></td></tr>
<tr><td>[12]</td><td>Vitesse sup. haute</td><td></td></tr>
<tr><td>[13]</td><td>Hors gamme retour</td><td></td></tr>
<tr><td>[14]</td><td>Inf.retour bas</td><td></td></tr>
<tr><td>[15]</td><td>Sup.retour haut</td><td></td></tr>
<tr><td>[16]</td><td>Avertis.thermiq.</td><td></td></tr>
<tr><td>[17]</td><td>Tens.sect.horsplage</td><td></td></tr>
<tr><td>[18]</td><td>Inversion</td><td></td></tr>
<tr><td>[19]</td><td>Avertissement</td><td></td></tr>
<tr><td>[20]</td><td>Alarme (arrêt)</td><td></td></tr>
<tr><td>[21]</td><td>Alarme (verrouillée)</td><td></td></tr>
<tr><td>[22]</td><td>Comparateur 0</td><td></td></tr>
</table>
</div>

<span id="page-327"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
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
<tr><td>[39]</td><td>Commande de démarrage</td><td></td></tr>
<tr><td>[40]</td><td>Variateur arrêté</td><td></td></tr>
<tr><td>[41]</td><td>Reset arrêt</td><td></td></tr>
<tr><td>[42]</td><td>Arrêt reset auto</td><td></td></tr>
<tr><td>[43]</td><td>Touche OK</td><td>La touche [OK] est actionnée. Uniquement disponible sur le LCP graphique.</td></tr>
<tr><td>[44]</td><td>Touche Reset</td><td>La touche [Reset] est actionnée. Uniquement disponible sur le LCP graphique.</td></tr>
<tr><td>[45]</td><td>Touche gauche</td><td>La touche [◄] est actionnée. Uniquement disponible sur le LCP graphique.</td></tr>
<tr><td>[46]</td><td>Touche droite</td><td>La touche [►] est actionnée. Uniquement disponible sur le LCP graphique.</td></tr>
<tr><td>[47]</td><td>Touche haut</td><td>La touche [▲] est actionnée. Uniquement disponible sur le LCP graphique.</td></tr>
<tr><td>[48]</td><td>Touche bas</td><td>La touche [▼] est actionnée. Uniquement disponible sur le LCP graphique.</td></tr>
<tr><td>[50]</td><td>Comparateur 4</td><td>Utiliser le résultat du comparateur 4.</td></tr>
<tr><td>[51]</td><td>Comparateur 5</td><td>Utiliser le résultat du comparateur 5.</td></tr>
<tr><td>[60]</td><td>Règle logique 4</td><td>Utiliser le résultat de la règle logique 4.</td></tr>
<tr><td>[61]</td><td>Règle logique 5</td><td>Utiliser le résultat de la règle logique 5.</td></tr>
<tr><td>[70]</td><td>Temporisation 3</td><td></td></tr>
<tr><td>[71]</td><td>Temporisation 4</td><td></td></tr>
</table>
</div>

![](../../_img/p0327-02.png){width=720px}

<span id="page-328"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[72]</td><td>Temporisation 5</td><td></td></tr>
<tr><td>[73]</td><td>Temporisation 6</td><td></td></tr>
<tr><td>[74]</td><td>Temporisation 7</td><td></td></tr>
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
<tr><td>[141]</td><td>ATEX ETR cur. alarm</td><td>Disponible si le paramètre 1-90 Protect. thermique mot. est réglé sur [20] ATEX ETR ou [21] Advanced ETR. Si l’alarme 166, ATEX ETR freq.lim.alarm est active, la sortie est 1.</td></tr>
<tr><td>[142]</td><td>ATEX ETR freq. warning</td><td>Disponible si le paramètre 1-90 Protect. thermique mot. est réglé sur [20] ATEX ETR ou [21] Advanced ETR. Si l’avertissement 163 ATEX ETR cur.lim.warning est actif, la sortie est 1.</td></tr>
<tr><td>[143]</td><td>ATEX ETR freq. alarm</td><td>Disponible si le paramètre 1-90 Protect. thermique mot. est réglé sur [20] ATEX ETR ou [21] Advanced ETR. Si l’avertissement 165 ATEX ETR freq.lim.warning est actif, la sortie est 1.</td></tr>
</table>
</div>

![](../../_img/p0328-02.png){width=701px}

<span id="page-329"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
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
<tr><td>[238]</td><td>RS Flipflop 8</td><td></td></tr>
<tr><td>[239]</td><td>RS Flipflop 9</td><td></td></tr>
<tr><td>[240]</td><td>Sortie digitale A</td><td></td></tr>
<tr><td>[241]</td><td>Sortie digitale B</td><td></td></tr>
<tr><td>[242]</td><td>Sortie digitale contr. logique avancé C</td><td></td></tr>
<tr><td>[243]</td><td>Sortie digitale contr. logique avancé D</td><td></td></tr>
<tr><td>[244]</td><td>Sortie digitale contr. logique avancé E</td><td></td></tr>
<tr><td>[245]</td><td>Sortie digitale contr. logique avancé F</td><td></td></tr>
</table>
</div>
