# 6.15.5 13-2* Temporisations

Utiliser le résultat (vrai ou faux) des temporisations pour définir directement un événement (voir le paramètre 13-51 Événement contr. log avancé) ou comme entrée booléenne dans une règle logique (voir le paramètre 13-40 Règle de Logique Booléenne 1, le paramètre 13-42 Règle de Logique Booléenne 2 ou le paramètre 13-44 Règle de Logique Booléenne 3). Une temporisation a pour valeur faux uniquement lorsqu’elle est déclenchée par une action, p. ex. [29] Start timer 1, à l’expiration de la temporisation saisie dans ce paramètre. Elle reprend ensuite la valeur vrai. Tous les paramètres de ce groupe sont des paramètres de tableau avec un indice de 0 à 9. Sélectionner l’indice 0 pour programmer la temporisation 0, l’indice 1 pour programmer la temporisation 1 et ainsi de suite.

## 13-20 Tempo.contrôleur de logique avancé

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 0, tableau [10]</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Timediff w/o DateID</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la valeur de durée de la temporisation programmée (sortie faux). Une temporisation est fausse uniquement si elle est déclenchée par une action (c.-à-d. _[29] Start timer 1_ ) et jusqu’à l’expiration du temps.
