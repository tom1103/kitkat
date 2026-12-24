# 6.15.1 Présentation du contrôle logique avancé

Avec le SLC, il est possible d’exécuter jusqu’à quatre séquences en parallèle. Lier les séquences pour créer des comportements spécifiques au client et à l’application à l’aide de règles logiques. En mode incendie/urgence actif, le fonctionnement lié au contrôle moteur est désactivé.

<span id="page-292"></span>

Le contrôle logique avancé (SLC) est une séquence d’actions définies par l’utilisateur (voir le paramètre 13-52 Action contr. logique avancé) exécutées par le SLC lorsque les événements associés définis par l’utilisateur (voir le paramètre 13-51 Événement contr. log avancé) sont évalués comme étant vrais par le SLC. La condition d’un événement peut être un état particulier ou le fait qu’une sortie provenant d’une règle logique ou d’un opérande comparateur devienne vrai. Cela entraîne une action associée comme illustré :

![](../../_img/p0292-02.png){width=682px}

**Illustration 62: Contrôle logique avancé (SLC)**

Les événements et actions sont numérotés et liés par paires. Cela signifie que lorsque le premier événement est satisfait (devient vrai), la première action est exécutée. Après cela, les conditions du deuxième événement sont évaluées et si elles sont vraies, la deuxième action est exécutée et ainsi de suite. Un seul événement est évalué à chaque fois. Si un événement est évalué comme étant faux, rien ne se passe (dans le SLC) pendant l’intervalle de balayage en cours et aucun autre événement n’est évalué. Cela signifie que lorsque le SLC démarre, il évalue le premier événement (et uniquement le premier) à chaque intervalle de balayage. Uniquement lorsque le premier événement est évalué comme étant vrai, le SLC exécute la première action et commence l’évaluation du deuxième événement. Il est possible de programmer de 1 à 20 événements et actions. Lorsque le dernier événement/la dernière action a été exécuté(e), la séquence recommence à partir du premier événement/de la première action.

Quatre séquences simultanées peuvent être définies avec jusqu’à 20 paires d’événements et d’actions chacune. Les séquences sont exécutées en même temps mais fonctionnent séparément. Par exemple, la séquence 1 peut avoir exécuté 3 actions, tandis que la séquence 2 attend toujours que son 1er événement se produise. Dans cet exemple, le paramètre 13-00 Mode contr. log avancé [0], le paramètre 13-01 Événement de démarrage [1]et le paramètre 13-02 Événement d’arrêt [2] correspondent à la séquence 1, la séquence 2, la séquence 3, etc.

**REMARQUE**

Les bascules, temporisations et règles logiques des comparateurs sont partagées entre les séquences.

<span id="page-293"></span>

![](../../_img/p0293-01.png){width=682px}

**Illustration 63: Exemple d’événements et d’actions**

### Démarrage et arrêt du SLC

Le démarrage et l’arrêt du SLC s’effectuent par la sélection de [1] Actif ou [0] Inactif au paramètre 13-00 Mode contr. log avancé. Le SLC démarre toujours à l’état 0 (où il évalue l’événement [0]). Le SLC démarre lorsque l’événement de démarrage (défini au paramètre 13-01 Événement de démarrage) est évalué comme étant vrai (à condition que Actif [1] soit sélectionné au paramètre 13-00 Mode contr. log avancé). Le SLC s’arrête lorsque l’événement d’arrêt (paramètre 13-02 Événement d’arrêt) est vrai. Le paramètre 13-03 Reset SLC réinitialise tous les paramètres SLC et démarre la programmation à partir de zéro.

**REMARQUE**

Le SLC est uniquement actif en mode Auto on, et non pas en mode Hand on.
