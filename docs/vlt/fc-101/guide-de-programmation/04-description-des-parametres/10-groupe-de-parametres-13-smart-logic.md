# 4.10 Groupe de paramètres 13- Smart Logic

## 4.10.1 Contrôle logique avancé (SLC)

Le contrôle logique avancé (SLC) est une séquence d’actions définies par l’utilisateur (voir le paramètre 13-52 SL Controller Action) exécutées par le SLC lorsque le SLC évalue l’événement associé défini par l’utilisateur (voir le paramètre 13-51 SL Controller Event [x]) comme étant Vrai. Les événements et actions sont numérotés et liés par paires. Cela signifie que lorsque [0] événement est satisfait (atteint la valeur vrai), [0] action est exécutée. Après l’exécution de cette action, les conditions de [1] événement sont évaluées. Si elles sont évaluées comme étant vraies, [1] action est alors exécutée, et ainsi de suite. Un seul événement est évalué à chaque fois. Si un événement est évalué comme étant faux, rien ne se passe (dans le SLC) pendant l’intervalle de balayage en cours et aucun autre événement n’est évalué. Cela signifie que lorsque le SLC démarre, il évalue [0] événement (et uniquement [0] événement) à chaque intervalle de balayage. Ce n’est que lorsque [0] événement est évalué comme étant vrai que le SLC exécute [0] action et commence l’évaluation de [1] événement. Il est possible de programmer de 1 à 20 événements et actions. Lorsque le dernier événement/la dernière action ont été exécutés, la séquence recommence à partir des [0] événement/[0] action.

<span id="page-126"></span>

![](../_img/p0126-01.png){width=684px}

**Illustration 15: Exemple avec trois événements/actions**

#### Démarrage et arrêt du SLC

Pour démarrer ou arrêter le SLC, sélectionner [1] On ou [2] Off au paramètre 13-00 SL Controller Mode. Le SLC démarre toujours à l’état 0 (où il évalue [0] événement). Le SLC démarre lorsque l’événement de démarrage (défini au paramètre 13-01 Start Event) est évalué comme étant vrai (si [1] On est sélectionné au paramètre 13-00 SL Controller Mode). Le SLC s’arrête lorsque l’événement d’arrêt (paramètre 13-02 Stop Event) est vrai. Le paramètre 13-03 Reset SLC réinitialise tous les paramètres du SLC et démarre la programmation à partir du début.

## 4.10.2 13-0* SLC Settings

Pour activer, désactiver et réinitialiser la séquence du contrôleur logique avancé, utiliser les réglages SLC. Les fonctions logiques et les comparateurs fonctionnent toujours en arrière-plan, ce qui permet un contrôle séparé des entrées et sorties digitales.

#### 13-00 SL Controller Mode

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] Off</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Pour permettre au contrôle logique avancé de démarrer en présence d’une commande de démarrage, p. ex. via une entrée digitale, sélectionner [1] On. Pour désactiver le contrôle logique avancé, sélectionner [0] Off.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Off</td><td>Désactive le contrôleur logique avancé.</td></tr>
<tr><td>[1]</td><td>On</td><td>Active le contrôleur logique avancé.</td></tr>
</table>
</div>

#### 13-01 Start Event

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[39] Start command</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Pour activer le contrôle logique avancé, sélectionner l’entrée booléenne (Vrai ou Faux).

<span id="page-127"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>False</td><td>Saisir la valeur fixe Faux dans la règle logique.</td></tr>
<tr><td>[1]</td><td>Vrai</td><td>Saisir la valeur fixe de True dans la règle logique.</td></tr>
<tr><td>[2]</td><td>Running</td><td>Le moteur fonctionne.</td></tr>
<tr><td>[3]</td><td>In range</td><td>Le moteur fonctionne dans les plages de courant programmées (paramètre 4-50 Warning Current Low et paramètre 4-51 Warning Current High).</td></tr>
<tr><td>[4]</td><td>On reference</td><td>Le moteur fonctionne à la vitesse de référence.</td></tr>
<tr><td>[7]</td><td>Out of current range</td><td>Le courant du moteur n’est pas dans la plage définie au paramètre 4-18 Current Limit.</td></tr>
<tr><td>[8]</td><td>Below I low</td><td>Le courant du moteur est inférieur à celui défini au paramètre 4-50 Warning Current Low.</td></tr>
<tr><td>[9]</td><td>Above I high</td><td>Le courant du moteur est supérieur à celui défini au paramètre 4-51 Warning Current High.</td></tr>
<tr><td>[16]</td><td>Thermal warning</td><td>L’avertissement thermique s’active lorsque la limite de température est dépassée dans le moteur, le variateur ou la thermistance.</td></tr>
<tr><td>[17]</td><td>Mains out of range</td><td>Avertissement ou alarme de perte de phase réseau si le paramètre 14-12 Function at Mains Imbalance n’est pas réglé sur [2] Disabled.</td></tr>
<tr><td>[18]</td><td>Reversing</td><td>Le variateur s’inverse.</td></tr>
<tr><td>[19]</td><td>Warning</td><td>Un avertissement est présent.</td></tr>
<tr><td>[20]</td><td>Alarm (trip)</td><td>Une alarme est présente.</td></tr>
<tr><td>[21]</td><td>Alarm (trip lock)</td><td>Une alarme verrouillée est présente.</td></tr>
<tr><td>[22]</td><td>Comparator 0</td><td>Utiliser le résultat du comparateur 0 dans la règle logique.</td></tr>
<tr><td>[23]</td><td>Comparator 1</td><td>Utiliser le résultat du comparateur 1 dans la règle logique.</td></tr>
<tr><td>[24]</td><td>Comparator 2</td><td>Utiliser le résultat du comparateur 2 dans la règle logique.</td></tr>
<tr><td>[25]</td><td>Comparator 3</td><td>Utiliser le résultat du comparateur 3 dans la règle logique.</td></tr>
<tr><td>[26]</td><td>Logic rule 0</td><td>Utiliser le résultat de la règle logique 0 dans la règle logique.</td></tr>
<tr><td>[27]</td><td>Logic rule 1</td><td>Utiliser le résultat de la règle logique 1 dans la règle logique.</td></tr>
<tr><td>[28]</td><td>Logic rule 2</td><td>Utiliser le résultat de la règle logique 2 dans la règle logique.</td></tr>
<tr><td>[29]</td><td>Logic rule 3</td><td>Utiliser le résultat de la règle logique 3 dans la règle logique.</td></tr>
<tr><td>[33]</td><td>Digital input DI18</td><td>Utiliser la valeur de DI18 dans la règle logique (haut = Vrai).</td></tr>
<tr><td>[34]</td><td>Digital input DI19</td><td>Utiliser la valeur de DI19 dans la règle logique (haut = Vrai).</td></tr>
<tr><td>[35]</td><td>Digital input DI27</td><td>Utiliser la valeur de DI27 dans la règle logique (haut = Vrai).</td></tr>
<tr><td>[36]</td><td>Digital input DI29</td><td>Utiliser la valeur de DI29 dans la règle logique (haut = Vrai).</td></tr>
<tr><td>[39]*</td><td>Start command</td><td>Cet événement est Vrai si le variateur est démarré par quelque moyen que ce soit (via une entrée digitale ou autre).</td></tr>
<tr><td>[40]</td><td>Drive stopped</td><td>Cet événement est Vrai si le variateur est arrêté ou mis en roue libre par quelque moyen que ce soit (via une entrée digitale ou autre).</td></tr>
</table>
</div>

<span id="page-128"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[42]</td><td>Auto Reset Trip</td><td>Cet événement est Vrai si le variateur est arrêté (mais sans alarme verrouillée) et si un reset automatique est émis.</td></tr>
<tr><td>[50]</td><td>Comparator 4</td><td>Utiliser le résultat du comparateur 4 dans la règle logique.</td></tr>
<tr><td>[51]</td><td>Comparator 5</td><td>Utiliser le résultat du comparateur 5 dans la règle logique.</td></tr>
<tr><td>[60]</td><td>Logic rule 4</td><td>Utiliser le résultat de la règle logique 4 dans la règle logique.</td></tr>
<tr><td>[61]</td><td>Logic rule 5</td><td>Utiliser le résultat de la règle logique 5 dans la règle logique.</td></tr>
<tr><td>[83]</td><td>Broken Belt</td><td>Une condition de courroie cassée a été détectée. Activer cette fonction dans le paramètre 22-60 Broken Belt Function.</td></tr>
</table>
</div>

#### 13-02 Stop Event

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[40] Drive stopped</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Sélectionner la condition (Vrai ou Faux) qui désactive le contrôleur logique avancé.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>False</td><td>Saisir la valeur fixe Faux dans la règle logique.</td></tr>
<tr><td>[1]</td><td>Vrai</td><td>Saisir la valeur fixe de True dans la règle logique.</td></tr>
<tr><td>[2]</td><td>Running</td><td>Voir le paramètre 13-01 Start Event pour une description plus détaillée.</td></tr>
<tr><td>[3]</td><td>In range</td><td>Voir le paramètre 13-01 Start Event pour une description plus détaillée.</td></tr>
<tr><td>[4]</td><td>On reference</td><td>Voir le paramètre 13-01 Start Event pour une description plus détaillée.</td></tr>
<tr><td>[7]</td><td>Out of current range</td><td>Voir le paramètre 13-01 Start Event pour une description plus détaillée.</td></tr>
<tr><td>[8]</td><td>Below I low</td><td>Voir le paramètre 13-01 Start Event pour une description plus détaillée.</td></tr>
<tr><td>[9]</td><td>Above I high</td><td>Voir le paramètre 13-01 Start Event pour une description plus détaillée.</td></tr>
<tr><td>[16]</td><td>Thermal warning</td><td>Voir le paramètre 13-01 Start Event pour une description plus détaillée.</td></tr>
<tr><td>[17]</td><td>Mains out of range</td><td>Voir le paramètre 13-01 Start Event pour une description plus détaillée.</td></tr>
<tr><td>[18]</td><td>Reversing</td><td>Voir le paramètre 13-01 Start Event pour une description plus détaillée.</td></tr>
<tr><td>[19]</td><td>Warning</td><td>Voir le paramètre 13-01 Start Event pour une description plus détaillée.</td></tr>
<tr><td>[20]</td><td>Alarm (trip)</td><td>Voir le paramètre 13-01 Start Event pour une description plus détaillée.</td></tr>
</table>
</div>

![](../_img/p0128-06.png){width=705px}

<span id="page-129"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[21]</td><td>Alarm (trip lock)</td><td>Voir le paramètre 13-01 Start Event pour une description plus détaillée.</td></tr>
<tr><td>[22]</td><td>Comparator 0</td><td>Utiliser le résultat du comparateur 0 dans la règle logique.</td></tr>
<tr><td>[23]</td><td>Comparator 1</td><td>Utiliser le résultat du comparateur 1 dans la règle logique.</td></tr>
<tr><td>[24]</td><td>Comparator 2</td><td>Utiliser le résultat du comparateur 2 dans la règle logique.</td></tr>
<tr><td>[25]</td><td>Comparator 3</td><td>Utiliser le résultat du comparateur 3 dans la règle logique.</td></tr>
<tr><td>[26]</td><td>Logic rule 0</td><td>Utiliser le résultat de la règle logique 0 dans la règle logique.</td></tr>
<tr><td>[27]</td><td>Logic rule 1</td><td>Utiliser le résultat de la règle logique 1 dans la règle logique.</td></tr>
<tr><td>[28]</td><td>Logic rule 2</td><td>Utiliser le résultat de la règle logique 2 dans la règle logique.</td></tr>
<tr><td>[29]</td><td>Logic rule 3</td><td>Utiliser le résultat de la règle logique 3 dans la règle logique.</td></tr>
<tr><td>[30]</td><td>SL Time-out 0</td><td>Utiliser le résultat de la temporisation 0 dans la règle logique.</td></tr>
<tr><td>[31]</td><td>SL Time-out 1</td><td>Utiliser le résultat de la temporisation 1 dans la règle logique.</td></tr>
<tr><td>[32]</td><td>SL Time-out 2</td><td>Utiliser le résultat de la temporisation 2 dans la règle logique.</td></tr>
<tr><td>[33]</td><td>Digital input DI18</td><td>Utiliser la valeur de DI18 dans la règle logique (haut = Vrai).</td></tr>
<tr><td>[34]</td><td>Digital input DI19</td><td>Utiliser la valeur de DI19 dans la règle logique (haut = Vrai).</td></tr>
<tr><td>[35]</td><td>Digital input DI27</td><td>Utiliser la valeur de DI27 dans la règle logique (haut = Vrai).</td></tr>
<tr><td>[36]</td><td>Digital input DI29</td><td>Utiliser la valeur de DI29 dans la règle logique (haut = Vrai).</td></tr>
<tr><td>[39]</td><td>Start command</td><td>Cet événement est Vrai si le variateur est démarré par quelque moyen que ce soit (via une entrée digitale ou autre).</td></tr>
<tr><td>[40]*</td><td>Drive stopped</td><td>Cet événement est Vrai si le variateur est arrêté ou mis en roue libre par quelque moyen que ce soit (via une entrée digitale ou autre).</td></tr>
<tr><td>[42]</td><td>Auto Reset Trip</td><td>Cet événement est Vrai si le variateur est arrêté (mais sans alarme verrouillée) et si un reset automatique est émis.</td></tr>
<tr><td>[50]</td><td>Comparator 4</td><td>Utiliser le résultat du comparateur 4 dans la règle logique.</td></tr>
<tr><td>[51]</td><td>Comparator 5</td><td>Utiliser le résultat du comparateur 5 dans la règle logique.</td></tr>
<tr><td>[60]</td><td>Logic rule 4</td><td>Utiliser le résultat de la règle logique 4 dans la règle logique.</td></tr>
<tr><td>[61]</td><td>Logic rule 5</td><td>Utiliser le résultat de la règle logique 5 dans la règle logique.</td></tr>
<tr><td>[70]</td><td>SL Time-out 3</td><td>Utiliser le résultat de la temporisation 3 dans la règle logique.</td></tr>
<tr><td>[71]</td><td>SL Time-out 4</td><td>Utiliser le résultat de la temporisation 4 dans la règle logique.</td></tr>
<tr><td>[72]</td><td>SL Time-out 5</td><td>Utiliser le résultat de la temporisation 5 dans la règle logique.</td></tr>
<tr><td>[73]</td><td>SL Time-out 6</td><td>Utiliser le résultat de la temporisation 6 dans la règle logique.</td></tr>
<tr><td>[74]</td><td>SL Time-out 7</td><td>Utiliser le résultat de la temporisation 7 dans la règle logique.</td></tr>
<tr><td>[81]</td><td>Dry Pump</td><td>Une condition de pompe à sec a été détectée. Activer cette fonction dans le paramètre 22-26 Dry Pump Function.</td></tr>
<tr><td>[82]</td><td>End of Curve</td><td>Une condition de fin de courbe a été détectée. Activer cette fonction au paramètre 22-50 End of Curve Function.</td></tr>
<tr><td>[83]</td><td>Broken Belt</td><td>Une condition de courroie cassée a été détectée. Activer cette fonction dans le paramètre 22-60 Broken Belt Function.</td></tr>
</table>
</div>

<span id="page-130"></span>

#### 13-03 Reset SLC

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] Do not reset SLC</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Do not reset SLC</td><td>Conserver les réglages programmés au groupe de paramètres 13-** Smart Logic.</td></tr>
<tr><td>[1]</td><td>Reset SLC</td><td>Réinitialiser tous les paramètres du groupe de paramètres 13-** Smart Logic aux réglages par défaut.</td></tr>
</table>
</div>

## 4.10.3 13-1* Comparators

Les comparateurs sont utilisés pour comparer des variables continues (comme la fréquence de sortie, le courant de sortie et l’entrée analogique) à des valeurs prédéfinies fixes.

![](../_img/p0130-05.png){width=684px}

**Illustration 16: Comparateurs**

De plus, les valeurs digitales sont comparées à des valeurs de temps fixes. Voir l’explication au paramètre 13-10 Comparator Operand. Les comparateurs sont évalués une fois par intervalle de balayage. Utiliser le résultat (Vrai ou Faux) directement. Tous les paramètres de ce groupe sont des paramètres de tableau avec un indice de 0 à 5. Choisir l’indice 0 pour programmer le comparateur 0, l’indice 1 pour programmer le comparateur 1, etc.

#### 13-10 Comparator Operand

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] Disabled</td><td><strong>Type de paramètre :</strong></td><td>Option, tableau [6]</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Sélectionner la variable qui doit être surveillée par le comparateur. Il s’agit d’un paramètre de tableau qui contient les valeurs des comparateurs 0 à 5.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th></tr>
<tr><td>[0]*</td><td>Disabled</td></tr>
<tr><td>[1]</td><td>Reference</td></tr>
<tr><td>[2]</td><td>Feedback</td></tr>
<tr><td>[3]</td><td>Motor speed</td></tr>
<tr><td>[4]</td><td>Motor Current</td></tr>
<tr><td>[6]</td><td>Motor power</td></tr>
</table>
</div>

![](../_img/p0130-12.png){width=703px}

<span id="page-131"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th></tr>
<tr><td>[7]</td><td>Motor voltage</td></tr>
<tr><td>[12]</td><td>Analog input AI53</td></tr>
<tr><td>[13]</td><td>Analog input AI54</td></tr>
<tr><td>[20]</td><td>Alarm number</td></tr>
<tr><td>[30]</td><td>Counter A</td></tr>
<tr><td>[31]</td><td>Counter B</td></tr>
<tr><td><strong>13-11 Comparator Operator</strong></td><td></td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[1] Approx. Equal (~)</td><td><strong>Type de paramètre :</strong></td><td>Option, tableau [6]</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Sélectionner l’opérateur à utiliser dans la comparaison. Il s’agit d’un paramètre de tableau qui contient les opérateurs de comparateur 0– 5.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Less Than (&lt;)</td><td>Sélectionner [0] Less Than (&lt;) pour que le résultat de l’évaluation soit Vrai lorsque la variable sélectionnée au paramètre 13-10 Comparator Operand est inférieure à la valeur fixe du paramètre 13-12 Comparator Value. Le résultat est Faux si la variable sélectionnée au paramètre 13-10 Comparator Operand est supérieure à la valeur fixe du paramètre 13-12 Comparator Value.</td></tr>
<tr><td>[1]*</td><td>Approx. Equal (~)</td><td>Sélectionner [1] Approx. Equal (~) pour que le résultat de l’évaluation soit Vrai lorsque la variable sélectionnée au paramètre 13-10 Comparator Operand est environ égale à la valeur fixe du paramètre 13-12 Comparator Value.</td></tr>
<tr><td>[2]</td><td>Greater Than (&gt;)</td><td>Sélectionner [2] Greater Than (&gt;) pour la logique inverse de l’option [0] Less Than (&lt;).</td></tr>
</table>
</div>

#### 13-12 Comparator Value

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.000</td><td><strong>Type de paramètre :</strong></td><td>Plage (-9999.000–9999.000), tableau [6]</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>-3</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Int32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Saisir le niveau de déclenchement de la variable surveillée par ce comparateur. Il s’agit d’un paramètre de tableau qui contient les valeurs des comparateurs 0 à 5.

## 4.10.4 13-2* Timers

Utiliser le résultat (Vrai ou Faux) des temporisations pour définir directement un événement (voir le paramètre 13-51 SL Controller Event) ou comme entrée booléenne dans une règle logique (voir le paramètre 13-40 Logic Rule Boolean 1, le paramètre 13-42 Logic Rule Boolean 2, ou le paramètre 13-44 Logic Rule Boolean 3). Une temporisation est Faux uniquement lorsqu’elle est déclenchée par une action (p. ex. [29] Start timer 1), à l’expiration de la temporisation saisie dans ce paramètre. Elle reprend ensuite la valeur Vrai.

<span id="page-132"></span>

Tous les paramètres de ce groupe sont des paramètres de tableau avec un indice de 0 à 2. Sélectionner l’indice 0 pour programmer la temporisation 0, l’indice 1 pour programmer la temporisation 1, etc.

#### 13-20 SL Controller Timer

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.00 s</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.00–3600.00 s), tableau [8]</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>-2</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Saisir la valeur de durée de la temporisation programmée (sortie Faux). Une temporisation est Faux uniquement si elle est déclenchée par une action (voir le paramètre 13-52 SL Controller Action [29–31] et le paramètre 13-52 SL Controller Action [70–74] Start timer X) et jusqu’à l’expiration de la temporisation. Les paramètres de tableau contiennent les temporisations 0 à 7.

## 4.10.5 13-4* Logic Rules

Associer jusqu’à trois entrées booléennes (entrées Vrai/Faux) à partir des temporisations, comparateurs, entrées digitales, bits d’état et événements à l’aide des opérateurs logiques ET, OU et PAS. Sélectionner les entrées booléennes pour le calcul au paramètre 13-40 Logic Rule Boolean 1, au paramètre 13-42 Logic Rule Boolean 2 et au paramètre 13-44 Logic Rule Boolean 3. Définir les opérateurs utilisés pour associer de manière logique les entrées sélectionnées au paramètre 13-41 Logic Rule Operator 1 et au paramètre 13-43 Logic Rule Operator 2.

![](../_img/p0132-07.png){width=684px}

**Illustration 17: Logic Rules**

#### Priorité de calcul

Les résultats du paramètre 13-40 Logic Rule Boolean 1, du paramètre 13-41 Opérateur de Règle Logique 1 et du paramètre 13-42 Logic Rule Boolean 2 sont calculés en premier. Le résultat (Vrai/Faux) de ce calcul est combiné avec les réglages du paramètre 13-43 Logic Rule Operator 2 et du paramètre 13-44 Logic Rule Boolean 3, ce qui donne le résultat final (Vrai/Faux) de la règle logique.

#### 13-40 Logic Rule Boolean 1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] False</td><td><strong>Type de paramètre :</strong></td><td>Option, tableau [6]</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Sélectionner la première entrée booléenne (Vrai ou Faux) pour la règle logique sélectionnée.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>False</td><td>Saisir la valeur fixe de False dans la règle logique.</td></tr>
<tr><td>[1]</td><td>True</td><td>Saisir la valeur fixe de True dans la règle logique.</td></tr>
<tr><td>[2]</td><td>Running</td><td>Voir le paramètre 13-01 Start Event pour une description plus détaillée.</td></tr>
</table>
</div>

![](../_img/p0132-15.png){width=705px}

<span id="page-133"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[3]</td><td>In range</td><td>Voir le paramètre 13-01 Start Event pour une description plus détaillée.</td></tr>
<tr><td>[4]</td><td>On reference</td><td>Voir le paramètre 13-01 Start Event pour une description plus détaillée.</td></tr>
<tr><td>[7]</td><td>Out of current range</td><td>Voir le paramètre 13-01 Start Event pour une description plus détaillée.</td></tr>
<tr><td>[8]</td><td>Below I low</td><td>Voir le paramètre 13-01 Start Event pour une description plus détaillée.</td></tr>
<tr><td>[9]</td><td>Above I high</td><td>Voir le paramètre 13-01 Start Event pour une description plus détaillée.</td></tr>
<tr><td>[16]</td><td>Thermal warning</td><td>Voir le paramètre 13-01 Start Event pour une description plus détaillée.</td></tr>
<tr><td>[17]</td><td>Mains out of range</td><td>Voir le paramètre 13-01 Start Event pour une description plus détaillée.</td></tr>
<tr><td>[18]</td><td>Reversing</td><td>Voir le paramètre 13-01 Start Event pour une description plus détaillée.</td></tr>
<tr><td>[19]</td><td>Warning</td><td>Voir le paramètre 13-01 Start Event pour une description plus détaillée.</td></tr>
<tr><td>[20]</td><td>Alarm (trip)</td><td>Voir le paramètre 13-01 Start Event pour une description plus détaillée.</td></tr>
<tr><td>[21]</td><td>Alarm (trip lock)</td><td>Voir le paramètre 13-01 Start Event pour une description plus détaillée.</td></tr>
<tr><td>[22]</td><td>Comparator 0</td><td>Utiliser le résultat du comparateur 0 dans la règle logique.</td></tr>
<tr><td>[23]</td><td>Comparator 1</td><td>Utiliser le résultat du comparateur 1 dans la règle logique.</td></tr>
<tr><td>[24]</td><td>Comparator 2</td><td>Utiliser le résultat du comparateur 2 dans la règle logique.</td></tr>
<tr><td>[25]</td><td>Comparator 3</td><td>Utiliser le résultat du comparateur 3 dans la règle logique.</td></tr>
<tr><td>[26]</td><td>Logic rule 0</td><td>Utiliser le résultat de la règle logique 0 dans la règle logique.</td></tr>
<tr><td>[27]</td><td>Logic rule 1</td><td>Utiliser le résultat de la règle logique 1 dans la règle logique.</td></tr>
<tr><td>[28]</td><td>Logic rule 2</td><td>Utiliser le résultat de la règle logique 2 dans la règle logique.</td></tr>
<tr><td>[29]</td><td>Logic rule 3</td><td>Utiliser le résultat de la règle logique 3 dans la règle logique.</td></tr>
<tr><td>[30]</td><td>SL Time-out 0</td><td>Utiliser le résultat de la temporisation 0 dans la règle logique.</td></tr>
<tr><td>[31]</td><td>SL Time-out 1</td><td>Utiliser le résultat de la temporisation 1 dans la règle logique.</td></tr>
<tr><td>[32]</td><td>SL Time-out 2</td><td>Utiliser le résultat de la temporisation 2 dans la règle logique.</td></tr>
<tr><td>[33]</td><td>Digital input DI18</td><td>Utiliser la valeur de DI18 dans la règle logique (haut = Vrai).</td></tr>
<tr><td>[34]</td><td>Digital input DI19</td><td>Utiliser la valeur de DI19 dans la règle logique (haut = Vrai).</td></tr>
<tr><td>[35]</td><td>Digital input DI27</td><td>Utiliser la valeur de DI27 dans la règle logique (haut = Vrai).</td></tr>
<tr><td>[36]</td><td>Digital input DI29</td><td>Utiliser la valeur de DI29 dans la règle logique (haut = Vrai).</td></tr>
<tr><td>[39]</td><td>Start command</td><td>Cette règle logique est Vrai si le variateur est démarré par quelque moyen que ce soit (via une entrée digitale ou autre).</td></tr>
</table>
</div>

<span id="page-134"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[40]|Drive stopped|Cette règle logique est Vrai si le variateur est arrêté ou mis en roue<br>libre par quelque moyen que ce soit (via une entrée digitale ou<br>autre).|
|[42]|Auto Reset Trip|Cette règle logique est Vrai si le variateur est arrêté (mais sans<br>alarme verrouillée) et si un reset automatique est émis.|
|[50]|Comparator 4|Utiliser le résultat du comparateur 4 dans la règle logique.|
|[51]|Comparator 5|Utiliser le résultat du comparateur 5 dans la règle logique.|
|[60]|Logic rule 4|Utiliser le résultat de la règle logique 4 dans la règle logique.|
|[61]|Logic rule 5|Utiliser le résultat de la règle logique 5 dans la règle logique.|
|[70]|SL Time-out 3|Utiliser le résultat de la temporisation 3 dans la règle logique.|
|[71]|SL Time-out 4|Utiliser le résultat de la temporisation 4 dans la règle logique.|
|[72]|SL Time-out 5|Utiliser le résultat de la temporisation 5 dans la règle logique.|
|[73]|SL Time-out 6|Utiliser le résultat de la temporisation 6 dans la règle logique.|
|[74]|SL Time-out 7|Utiliser le résultat de la temporisation 7 dans la règle logique.|
|[81]|Dry Pump|Une condition de pompe à sec a été détectée. Activer cette<br>fonction dans leparamètre 22-26 Dry Pump Function.|
|[82]|End of Curve|Une condition de fin de courbe a été détectée. Activer cette<br>fonction auparamètre 22-50 End of Curve Function.|
|[83]|Broken Belt|Une condition de courroie cassée a été détectée. Activer cette<br>fonction dans leparamètre 22-60 Broken Belt Function.|
|**13-41 Logic Rule Operator 1**|||

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] Disabled</td><td><strong>Type de paramètre :</strong></td><td>Option, tableau [6]</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Sélectionner le premier opérateur logique à utiliser sur les entrées booléennes à partir du paramètre 13-40 Logic Rule Boolean 1 et du paramètre 13-42 Logic Rule Boolean 2. C’est un paramètre sous forme de tableau contenant les opérateurs logiques 0 à 5.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th></tr>
<tr><td>[0]*</td><td>Disabled</td></tr>
<tr><td>[1]</td><td>AND</td></tr>
<tr><td>[2]</td><td>OR</td></tr>
<tr><td>[3]</td><td>AND NOT</td></tr>
<tr><td>[4]</td><td>OR NOT</td></tr>
<tr><td>[5]</td><td>NOT AND</td></tr>
<tr><td>[6]</td><td>NOT OR</td></tr>
<tr><td>[7]</td><td>NOT AND NOT</td></tr>
<tr><td>[8]</td><td>NOT OR NOT</td></tr>
</table>
</div>

![](../_img/p0134-05.png){width=703px}

<span id="page-135"></span>

#### 13-42 Logic Rule Boolean 2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] False</td><td><strong>Type de paramètre :</strong></td><td>Option, tableau [6]</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Sélectionner la deuxième entrée booléenne (Vrai ou Faux) pour la règle logique sélectionnée.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>False</td><td>Saisir la valeur fixe de False dans la règle logique.</td></tr>
<tr><td>[1]</td><td>True</td><td>Saisir la valeur fixe de True dans la règle logique.</td></tr>
<tr><td>[2]</td><td>Running</td><td>Voir le paramètre 13-01 Start Event pour une description plus détaillée.</td></tr>
<tr><td>[3]</td><td>In range</td><td>Voir le paramètre 13-01 Start Event pour une description plus détaillée.</td></tr>
<tr><td>[4]</td><td>On reference</td><td>Voir le paramètre 13-01 Start Event pour une description plus détaillée.</td></tr>
<tr><td>[7]</td><td>Out of current range</td><td>Voir le paramètre 13-01 Start Event pour une description plus détaillée.</td></tr>
<tr><td>[8]</td><td>Below I low</td><td>Voir le paramètre 13-01 Start Event pour une description plus détaillée.</td></tr>
<tr><td>[9]</td><td>Above I high</td><td>Voir le paramètre 13-01 Start Event pour une description plus détaillée.</td></tr>
<tr><td>[16]</td><td>Thermal warning</td><td>Voir le paramètre 13-01 Start Event pour une description plus détaillée.</td></tr>
<tr><td>[17]</td><td>Mains out of range</td><td>Voir le paramètre 13-01 Start Event pour une description plus détaillée.</td></tr>
<tr><td>[18]</td><td>Reversing</td><td>Voir le paramètre 13-01 Start Event pour une description plus détaillée.</td></tr>
<tr><td>[19]</td><td>Warning</td><td>Voir le paramètre 13-01 Start Event pour une description plus détaillée.</td></tr>
<tr><td>[20]</td><td>Alarm (trip)</td><td>Voir le paramètre 13-01 Start Event pour une description plus détaillée.</td></tr>
<tr><td>[21]</td><td>Alarm (trip lock)</td><td>Voir le paramètre 13-01 Start Event pour une description plus détaillée.</td></tr>
<tr><td>[22]</td><td>Comparator 0</td><td>Utiliser le résultat du comparateur 0 dans la règle logique.</td></tr>
<tr><td>[23]</td><td>Comparator 1</td><td>Utiliser le résultat du comparateur 1 dans la règle logique.</td></tr>
<tr><td>[24]</td><td>Comparator 2</td><td>Utiliser le résultat du comparateur 2 dans la règle logique.</td></tr>
<tr><td>[25]</td><td>Comparator 3</td><td>Utiliser le résultat du comparateur 3 dans la règle logique.</td></tr>
<tr><td>[26]</td><td>Logic rule 0</td><td>Utiliser le résultat de la règle logique 0 dans la règle logique.</td></tr>
<tr><td>[27]</td><td>Logic rule 1</td><td>Utiliser le résultat de la règle logique 1 dans la règle logique.</td></tr>
<tr><td>[28]</td><td>Logic rule 2</td><td>Utiliser le résultat de la règle logique 2 dans la règle logique.</td></tr>
<tr><td>[29]</td><td>Logic rule 3</td><td>Utiliser le résultat de la règle logique 3 dans la règle logique.</td></tr>
</table>
</div>

<span id="page-136"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[30]</td><td>SL Time-out 0</td><td>Utiliser le résultat de la temporisation 0 dans la règle logique.</td></tr>
<tr><td>[31]</td><td>SL Time-out 1</td><td>Utiliser le résultat de la temporisation 1 dans la règle logique.</td></tr>
<tr><td>[32]</td><td>SL Time-out 2</td><td>Utiliser le résultat de la temporisation 2 dans la règle logique.</td></tr>
<tr><td>[33]</td><td>Digital input DI18</td><td>Utiliser la valeur de DI18 dans la règle logique (haut = Vrai).</td></tr>
<tr><td>[34]</td><td>Digital input DI19</td><td>Utiliser la valeur de DI19 dans la règle logique (haut = Vrai).</td></tr>
<tr><td>[35]</td><td>Digital input DI27</td><td>Utiliser la valeur de DI27 dans la règle logique (haut = Vrai).</td></tr>
<tr><td>[36]</td><td>Digital input DI29</td><td>Utiliser la valeur de DI29 dans la règle logique (haut = Vrai).</td></tr>
<tr><td>[39]</td><td>Start command</td><td>Cette règle logique est Vrai si le variateur est démarré par quelque moyen que ce soit (via une entrée digitale ou autre).</td></tr>
<tr><td>[40]</td><td>Drive stopped</td><td>Cette règle logique est Vrai si le variateur est arrêté ou mis en roue libre par quelque moyen que ce soit (via une entrée digitale ou autre).</td></tr>
<tr><td>[42]</td><td>Auto Reset Trip</td><td>Cette règle logique est Vrai si le variateur est arrêté (mais sans alarme verrouillée) et si un reset automatique est émis.</td></tr>
<tr><td>[50]</td><td>Comparator 4</td><td>Utiliser le résultat du comparateur 4 dans la règle logique.</td></tr>
<tr><td>[51]</td><td>Comparator 5</td><td>Utiliser le résultat du comparateur 5 dans la règle logique.</td></tr>
<tr><td>[60]</td><td>Logic rule 4</td><td>Utiliser le résultat de la règle logique 4 dans la règle logique.</td></tr>
<tr><td>[61]</td><td>Logic rule 5</td><td>Utiliser le résultat de la règle logique 5 dans la règle logique.</td></tr>
<tr><td>[70]</td><td>SL Time-out 3</td><td>Utiliser le résultat de la temporisation 3 dans la règle logique.</td></tr>
<tr><td>[71]</td><td>SL Time-out 4</td><td>Utiliser le résultat de la temporisation 4 dans la règle logique.</td></tr>
<tr><td>[72]</td><td>SL Time-out 5</td><td>Utiliser le résultat de la temporisation 5 dans la règle logique.</td></tr>
<tr><td>[73]</td><td>SL Time-out 6</td><td>Utiliser le résultat de la temporisation 6 dans la règle logique.</td></tr>
<tr><td>[74]</td><td>SL Time-out 7</td><td>Utiliser le résultat de la temporisation 7 dans la règle logique.</td></tr>
<tr><td>[81]</td><td>Dry Pump</td><td>Une condition de pompe à sec a été détectée. Activer cette fonction dans le paramètre 22-26 Dry Pump Function.</td></tr>
<tr><td>[82]</td><td>End of Curve</td><td>Une condition de fin de courbe a été détectée. Activer cette fonction au paramètre 22-50 End of Curve Function.</td></tr>
<tr><td>[83]</td><td>Broken Belt</td><td>Une condition de courroie cassée a été détectée. Activer cette fonction dans le paramètre 22-60 Broken Belt Function.</td></tr>
</table>
</div>

#### 13-43 Logic Rule Operator 2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] Disabled</td><td><strong>Type de paramètre :</strong></td><td>Option, tableau [6]</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Sélectionner le deuxième opérateur logique à utiliser sur les entrées booléennes à partir du paramètre 13-40 Logic Rule Boolean 1, du paramètre 13-41 Logic Rule Operator 1, et du paramètre 13-42 Logic Rule Boolean 2. C’est un paramètre sous forme de tableau contenant les opérateurs logiques 0 à 5.

<span id="page-137"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th></tr>
<tr><td>[0]*</td><td>Disabled</td></tr>
<tr><td>[1]</td><td>AND</td></tr>
<tr><td>[2]</td><td>OR</td></tr>
<tr><td>[3]</td><td>AND NOT</td></tr>
<tr><td>[4]</td><td>OR NOT</td></tr>
<tr><td>[5]</td><td>NOT AND</td></tr>
<tr><td>[6]</td><td>NOT OR</td></tr>
<tr><td>[7]</td><td>NOT AND NOT</td></tr>
<tr><td>[8]</td><td>NOT OR NOT</td></tr>
</table>
</div>

#### 13-44 Logic Rule Boolean 3

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] False</td><td><strong>Type de paramètre :</strong></td><td>Option, tableau [6]</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Sélectionner la troisième entrée booléenne (Vrai ou Faux) pour la règle logique sélectionnée. Il s’agit d’un paramètre de tableau contenant les règles logiques 0 à 5.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>False</td><td>Saisir la valeur fixe de False dans la règle logique.</td></tr>
<tr><td>[1]</td><td>True</td><td>Saisir la valeur fixe de True dans la règle logique.</td></tr>
<tr><td>[2]</td><td>Running</td><td>Voir le paramètre 13-01 Start Event pour une description plus détaillée.</td></tr>
<tr><td>[3]</td><td>In range</td><td>Voir le paramètre 13-01 Start Event pour une description plus détaillée.</td></tr>
<tr><td>[4]</td><td>On reference</td><td>Voir le paramètre 13-01 Start Event pour une description plus détaillée.</td></tr>
<tr><td>[7]</td><td>Out of current range</td><td>Voir le paramètre 13-01 Start Event pour une description plus détaillée.</td></tr>
<tr><td>[8]</td><td>Below I low</td><td>Voir le paramètre 13-01 Start Event pour une description plus détaillée.</td></tr>
<tr><td>[9]</td><td>Above I high</td><td>Voir le paramètre 13-01 Start Event pour une description plus détaillée.</td></tr>
<tr><td>[16]</td><td>Thermal warning</td><td>Voir le paramètre 13-01 Start Event pour une description plus détaillée.</td></tr>
<tr><td>[17]</td><td>Mains out of range</td><td>Voir le paramètre 13-01 Start Event pour une description plus détaillée.</td></tr>
<tr><td>[18]</td><td>Reversing</td><td>Voir le paramètre 13-01 Start Event pour une description plus détaillée.</td></tr>
<tr><td>[19]</td><td>Warning</td><td>Voir le paramètre 13-01 Start Event pour une description plus détaillée.</td></tr>
</table>
</div>

![](../_img/p0137-06.png){width=705px}

<span id="page-138"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[20]</td><td>Alarm (trip)</td><td>Voir le paramètre 13-01 Start Event pour une description plus détaillée.</td></tr>
<tr><td>[21]</td><td>Alarm (trip lock)</td><td>Voir le paramètre 13-01 Start Event pour une description plus détaillée.</td></tr>
<tr><td>[22]</td><td>Comparator 0</td><td>Utiliser le résultat du comparateur 0 dans la règle logique.</td></tr>
<tr><td>[23]</td><td>Comparator 1</td><td>Utiliser le résultat du comparateur 1 dans la règle logique.</td></tr>
<tr><td>[24]</td><td>Comparator 2</td><td>Utiliser le résultat du comparateur 2 dans la règle logique.</td></tr>
<tr><td>[25]</td><td>Comparator 3</td><td>Utiliser le résultat du comparateur 3 dans la règle logique.</td></tr>
<tr><td>[26]</td><td>Logic rule 0</td><td>Utiliser le résultat de la règle logique 0 dans la règle logique.</td></tr>
<tr><td>[27]</td><td>Logic rule 1</td><td>Utiliser le résultat de la règle logique 1 dans la règle logique.</td></tr>
<tr><td>[28]</td><td>Logic rule 2</td><td>Utiliser le résultat de la règle logique 2 dans la règle logique.</td></tr>
<tr><td>[29]</td><td>Logic rule 3</td><td>Utiliser le résultat de la règle logique 3 dans la règle logique.</td></tr>
<tr><td>[30]</td><td>SL Time-out 0</td><td>Utiliser le résultat de la temporisation 0 dans la règle logique.</td></tr>
<tr><td>[31]</td><td>SL Time-out 1</td><td>Utiliser le résultat de la temporisation 1 dans la règle logique.</td></tr>
<tr><td>[32]</td><td>SL Time-out 2</td><td>Utiliser le résultat de la temporisation 2 dans la règle logique.</td></tr>
<tr><td>[33]</td><td>Digital input DI18</td><td>Utiliser la valeur de DI18 dans la règle logique (haut = Vrai).</td></tr>
<tr><td>[34]</td><td>Digital input DI19</td><td>Utiliser la valeur de DI19 dans la règle logique (haut = Vrai).</td></tr>
<tr><td>[35]</td><td>Digital input DI27</td><td>Utiliser la valeur de DI27 dans la règle logique (haut = Vrai).</td></tr>
<tr><td>[36]</td><td>Digital input DI29</td><td>Utiliser la valeur de DI29 dans la règle logique (haut = Vrai).</td></tr>
<tr><td>[39]</td><td>Start command</td><td>Cette règle logique est Vrai si le variateur est démarré par quelque moyen que ce soit (via une entrée digitale ou autre).</td></tr>
<tr><td>[40]</td><td>Drive stopped</td><td>Cette règle logique est Vrai si le variateur est arrêté ou mis en roue libre par quelque moyen que ce soit (via une entrée digitale ou autre).</td></tr>
<tr><td>[42]</td><td>Auto Reset Trip</td><td>Cette règle logique est Vrai si le variateur est arrêté (mais sans alarme verrouillée) et si un reset automatique est émis.</td></tr>
<tr><td>[50]</td><td>Comparator 4</td><td>Utiliser le résultat du comparateur 4 dans la règle logique.</td></tr>
<tr><td>[51]</td><td>Comparator 5</td><td>Utiliser le résultat du comparateur 5 dans la règle logique.</td></tr>
<tr><td>[60]</td><td>Logic rule 4</td><td>Utiliser le résultat de la règle logique 4 dans la règle logique.</td></tr>
<tr><td>[61]</td><td>Logic rule 5</td><td>Utiliser le résultat de la règle logique 5 dans la règle logique.</td></tr>
<tr><td>[70]</td><td>SL Time-out 3</td><td>Utiliser le résultat de la temporisation 3 dans la règle logique.</td></tr>
<tr><td>[71]</td><td>SL Time-out 4</td><td>Utiliser le résultat de la temporisation 4 dans la règle logique.</td></tr>
<tr><td>[72]</td><td>SL Time-out 5</td><td>Utiliser le résultat de la temporisation 5 dans la règle logique.</td></tr>
<tr><td>[73]</td><td>SL Time-out 6</td><td>Utiliser le résultat de la temporisation 6 dans la règle logique.</td></tr>
<tr><td>[74]</td><td>SL Time-out 7</td><td>Utiliser le résultat de la temporisation 7 dans la règle logique.</td></tr>
<tr><td>[81]</td><td>Dry Pump</td><td>Une condition de pompe à sec a été détectée. Activer cette fonction dans le paramètre 22-26 Dry Pump Function.</td></tr>
</table>
</div>

<span id="page-139"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[82]</td><td>End of Curve</td><td>Une condition de fin de courbe a été détectée. Activer cette fonction au paramètre 22-50 End of Curve Function.</td></tr>
<tr><td>[83]</td><td>Broken Belt</td><td>Une condition de courroie cassée a été détectée. Activer cette fonction dans le paramètre 22-60 Broken Belt Function.</td></tr>
</table>
</div>

## 4.10.6 13-5* States 13-51 SL Controller Event

Paramètres de programmation du contrôleur logique avancé.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] False</td><td><strong>Type de paramètre :</strong></td><td>Option, tableau [20]</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Sélectionner l’entrée booléenne (Vrai ou Faux) pour définir l’événement de contrôleur logique avancé. Voir le paramètre 13-02 Stop Event pour une description plus détaillée des options et de leurs fonctions. C’est un paramètre sous forme de tableau contenant les événements de SLC 0 à 19.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th></tr>
<tr><td>[0]*</td><td>False</td></tr>
<tr><td>[1]</td><td>True</td></tr>
<tr><td>[2]</td><td>Running</td></tr>
<tr><td>[3]</td><td>In range</td></tr>
<tr><td>[4]</td><td>On reference</td></tr>
<tr><td>[7]</td><td>Out of current range</td></tr>
<tr><td>[8]</td><td>Below I low</td></tr>
<tr><td>[9]</td><td>Above I high</td></tr>
<tr><td>[16]</td><td>Thermal warning</td></tr>
<tr><td>[17]</td><td>Mains out of range</td></tr>
<tr><td>[18]</td><td>Reversing</td></tr>
<tr><td>[19]</td><td>Warning</td></tr>
<tr><td>[20]</td><td>Alarm (trip)</td></tr>
<tr><td>[21]</td><td>Alarm (trip lock)</td></tr>
<tr><td>[22]</td><td>Comparator 0</td></tr>
<tr><td>[23]</td><td>Comparator 1</td></tr>
<tr><td>[24]</td><td>Comparator 2</td></tr>
<tr><td>[25]</td><td>Comparator 3</td></tr>
<tr><td>[26]</td><td>Logic rule 0</td></tr>
<tr><td>[27]</td><td>Logic rule 1</td></tr>
<tr><td>[28]</td><td>Logic rule 2</td></tr>
</table>
</div>

![](../_img/p0139-07.png){width=703px}

<span id="page-140"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th></tr>
<tr><td>[29]</td><td>Logic rule 3</td></tr>
<tr><td>[30]</td><td>SL time-out 0</td></tr>
<tr><td>[31]</td><td>SL time-out 1</td></tr>
<tr><td>[32]</td><td>SL time-out 2</td></tr>
<tr><td>[33]</td><td>Digital input DI18</td></tr>
<tr><td>[34]</td><td>Digital input DI19</td></tr>
<tr><td>[35]</td><td>Digital input DI27</td></tr>
<tr><td>[36]</td><td>Digital input DI29</td></tr>
<tr><td>[39]</td><td>Start command</td></tr>
<tr><td>[40]</td><td>Drive stopped</td></tr>
<tr><td>[42]</td><td>Auto reset trip</td></tr>
<tr><td>[50]</td><td>Comparator 4</td></tr>
<tr><td>[51]</td><td>Comparator 5</td></tr>
<tr><td>[60]</td><td>Logic rule 4</td></tr>
<tr><td>[61]</td><td>Logic rule 5</td></tr>
<tr><td>[70]</td><td>SL time-out 3</td></tr>
<tr><td>[71]</td><td>SL time-out 4</td></tr>
<tr><td>[72]</td><td>SL time-out 5</td></tr>
<tr><td>[73]</td><td>SL time-out 6</td></tr>
<tr><td>[74]</td><td>SL time-out 7</td></tr>
<tr><td>[81]</td><td>Dry Pump</td></tr>
<tr><td>[82]</td><td>End of curve</td></tr>
<tr><td>[83]</td><td>Broken belt</td></tr>
</table>
</div>

#### 13-52 SL Controller Action

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] Disabled</td><td><strong>Type de paramètre :</strong></td><td>Option, tableau [20]</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Sélectionner l’action correspondant à l’événement SLC. Les actions sont exécutées lorsque l’événement correspondant (défini dans le paramètre 13-51 SL Controller Event) est évalué comme étant Vrai. C’est un paramètre sous forme de tableau contenant les actions de SLC 0 à 19.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Disabled</td><td>Cette fonction n’est pas activée.</td></tr>
<tr><td>[1]</td><td>No action</td><td>Aucune action.</td></tr>
<tr><td>[2]</td><td>Select setup 1</td><td>Régler le process actif (paramètre 0-10 Active Set-up) sur setup 1.</td></tr>
<tr><td>[3]</td><td>Select setup 2</td><td>Régler le process actif (paramètre 0-10 Active Set-up) sur setup 2.</td></tr>
</table>
</div>

<span id="page-141"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[10]</td><td>Select preset ref 0</td><td>Sélectionner la référence prédéfinie 0.</td></tr>
<tr><td>[11]</td><td>Select preset ref 1</td><td>Sélectionner la référence prédéfinie 1.</td></tr>
<tr><td>[12]</td><td>Select preset ref 2</td><td>Sélectionner la référence prédéfinie 2.</td></tr>
<tr><td>[13]</td><td>Select preset ref 3</td><td>Sélectionner la référence prédéfinie 3.</td></tr>
<tr><td>[14]</td><td>Select preset ref 4</td><td>Sélectionner la référence prédéfinie 4.</td></tr>
<tr><td>[15]</td><td>Select preset ref 5</td><td>Sélectionner la référence prédéfinie 5.</td></tr>
<tr><td>[16]</td><td>Select preset ref 6</td><td>Sélectionner la référence prédéfinie 6.</td></tr>
<tr><td>[17]</td><td>Select preset ref 7</td><td>Sélectionner la référence prédéfinie 7. Si l’on modifie la référence prédéfinie active, elle fusionne avec d’autres commandes de référence prédéfinie provenant des entrées digitales ou via un bus de terrain.</td></tr>
<tr><td>[18]</td><td>Select ramp 1</td><td>Sélectionner la rampe 1.</td></tr>
<tr><td>[19]</td><td>Select ramp 2</td><td>Sélectionner la rampe 2.</td></tr>
<tr><td>[22]</td><td>Run</td><td>Émettre une commande de démarrage à destination du variateur.</td></tr>
<tr><td>[23]</td><td>Run reverse</td><td>Émettre une commande de démarrage inversé à destination du variateur.</td></tr>
<tr><td>[24]</td><td>Stop</td><td>Émettre une commande d’arrêt à destination du variateur.</td></tr>
<tr><td>[25]</td><td>Qstop</td><td>Émettre une commande d’arrêt rapide à destination du variateur.</td></tr>
<tr><td>[26]</td><td>DC Brake</td><td>Émettre une commande d’arrêt CC à destination du variateur.</td></tr>
<tr><td>[27]</td><td>Coast</td><td>Le variateur passe immédiatement en roue libre. Toutes les commandes d’arrêt, y compris celui de roue libre, arrêtent le SLC.</td></tr>
<tr><td>[28]</td><td>Freeze output</td><td>Gèle la fréquence de sortie du variateur.</td></tr>
<tr><td>[29]</td><td>Start timer 0</td><td>Démarrer la temporisation 0, voir le paramètre 13-20 SL Controller Timer pour une description plus détaillée.</td></tr>
<tr><td>[30]</td><td>Start timer 1</td><td>Démarrer la temporisation 1, voir le paramètre 13-20 SL Controller Timer pour une description plus détaillée.</td></tr>
<tr><td>[31]</td><td>Start timer 2</td><td>Démarrer la temporisation 2, voir le paramètre 13-20 SL Controller Timer pour une description plus détaillée.</td></tr>
<tr><td>[32]</td><td>Set digital out A low</td><td>Toute sortie avec sortie digitale 1 sélectionnée est basse (inactive).</td></tr>
<tr><td>[33]</td><td>Set digital out B low</td><td>Toute sortie avec sortie digitale 2 sélectionnée est basse (inactive).</td></tr>
<tr><td>[34]</td><td>Set digital out C low</td><td>Toute sortie avec sortie digitale 3 sélectionnée est basse (inactive).</td></tr>
<tr><td>[35]</td><td>Set digital out D low</td><td>Toute sortie avec sortie digitale 4 sélectionnée est basse (inactive).</td></tr>
<tr><td>[38]</td><td>Set digital out A high</td><td>Toute sortie avec sortie digitale 1 sélectionnée est haute (fermée).</td></tr>
<tr><td>[39]</td><td>Set digital out B high</td><td>Toute sortie avec sortie digitale 2 sélectionnée est haute (fermée).</td></tr>
<tr><td>[40]</td><td>Set digital out C high</td><td>Toute sortie avec sortie digitale 3 sélectionnée est haute (fermée).</td></tr>
<tr><td>[41]</td><td>Set digital out D high</td><td>Toute sortie avec sortie digitale 4 sélectionnée est haute (fermée).</td></tr>
<tr><td>[60]</td><td>Reset Counter A</td><td>Réinitialise le compteur A sur 0.</td></tr>
<tr><td>[61]</td><td>Reset Counter B</td><td>Réinitialise le compteur B sur 0.</td></tr>
</table>
</div>

<span id="page-142"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[70]</td><td>Start Timer 3</td><td>Démarrer la temporisation 3, voir le paramètre 13-20 SL Controller Timer pour une description plus détaillée.</td></tr>
<tr><td>[71]</td><td>Start Timer 4</td><td>Démarrer la temporisation 4, voir le paramètre 13-20 SL Controller Timer pour une description plus détaillée.</td></tr>
<tr><td>[72]</td><td>Start Timer 5</td><td>Démarrer la temporisation 5, voir le paramètre 13-20 SL Controller Timer pour une description plus détaillée.</td></tr>
<tr><td>[73]</td><td>Start Timer 6</td><td>Démarrer la temporisation 6, voir le paramètre 13-20 SL Controller Timer pour une description plus détaillée.</td></tr>
<tr><td>[74]</td><td>Start Timer 7</td><td>Démarrer la temporisation 7, voir le paramètre 13-20 SL Controller Timer pour une description plus détaillée.</td></tr>
<tr><td>[100]</td><td>Reset Alarm</td><td>Réinitialiser l’alarme.</td></tr>
</table>
</div>
