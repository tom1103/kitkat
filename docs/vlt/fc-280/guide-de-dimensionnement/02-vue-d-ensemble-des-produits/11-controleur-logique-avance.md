# 2.11 Contrôleur logique avancé

La condition d'un événement peut être un état particulier ou le fait qu'une sortie provenant d'une règle logique ou d'un opérande comparateur devienne VRAI (TRUE). Cela entraîne une action associée comme indiqué sur l'Illustration 2.34.

![](../_img/p0048-15.png){width=305px}

**Illustration 2.34 Action associée**

Les événements et actions sont numérotés et liés par paires. Cela signifie que lorsque l'événement [0] est satisfait (atteint la valeur VRAI), l'action [0] est exécutée. Après cela, les conditions d'événement [1] sont évaluées et si elles s'avèrent être VRAI, l'action [1] est exécutée et ainsi de suite. Un seul événement est évalué à chaque fois. Si un événement est évalué comme étant FAUX, rien ne se passe (dans le SLC) pendant l'intervalle de balayage en cours et aucun autre événement n'est évalué. Lorsque le SLC démarre, il évalue l'événement [0] (et uniquement l'événement [0]) à chaque intervalle de balayage. Uniquement lorsque l'événement [0] est évalué comme étant vrai, le SLC exécute l'action [0] et commence l’évaluation de l'événement [1]. Il est possible de programmer de 1 à 20 événements et actions. Lorsque le dernier événement/action a été exécuté, la séquence recommence à partir de l'événement [0]/action [0]. L'Illustration 2.35 donne un exemple avec trois événements/actions :

Le Contrôleur logique avancé (SLC) est une séquence d'actions définies par l'utilisateur (voir paramétre 13-52 Action contr. logique avancé [x]) exécutées par le SLC lorsque l'événement associé défini par l'utilisateur (voir paramétre 13-51 Événement contr. log avancé [x]) est évalué comme étant vrai par le SLC.

<span id="page-49"></span>

![](../_img/p0049-03.png){width=301px}

**Illustration 2.35 Séquence avec trois événements/actions**

## Comparateurs

Les comparateurs sont utilisés pour comparer des variables continues (p. ex. fréquence de sortie, courant de sortie et entrée analogique) à des valeurs prédéfinies fixes.

![](../_img/p0049-07.png){width=305px}

**Illustration 2.36 Comparateurs**

## Règles logiques

Associer jusqu'à trois entrées booléennes (entrées VRAI/ FAUX) à partir des temporisateurs, comparateurs, entrées digitales, bits d'état et événements à l'aide des opérateurs logiques ET, OU, PAS.

![](../_img/p0049-11.png){width=302px}

*Illustration 2.37 Règles logiques*
