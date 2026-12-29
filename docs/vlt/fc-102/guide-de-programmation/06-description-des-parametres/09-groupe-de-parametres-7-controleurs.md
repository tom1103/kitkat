# 6.9 Groupe de paramètres 7- Contrôleurs

## 6.9.1 Speed PID Droop

Cette fonction permet une répartition précise du couple entre plusieurs moteurs sur un arbre mécanique commun. Elle sert pour les applications maritimes et minières pour lesquelles la redondance et une dynamique plus élevée sont nécessaires. Cette fonction permet de réduire l’inertie en utilisant plusieurs petits moteurs au lieu d’un seul moteur plus gros.

<span id="page-219"></span>

![](../_img/p0219-01.png){width=682px}

**Illustration 59: Concept de la fonction Speed PID Droop**

La valeur du paramètre 7-01 Speed PID Droop garantit que la charge est répartie équitablement entre les moteurs. Si le couple sur le moteur est égal à 100 % du couple moteur nominal, le variateur réduit sa sortie vers ce moteur de 100 % de la valeur indiquée au paramètre 7-01 Speed PID Droop. Si le couple est égal à 50 % du couple moteur nominal, le variateur réduit sa sortie vers ce moteur de 50 % de la valeur indiquée au paramètre 7-01 Speed PID Droop. Cela garantit que les moteurs partagent la charge uniformément. L’utilisation de cette fonction peut avoir comme effet secondaire que la vitesse réelle de l’arbre ne corresponde pas exactement à la référence. Elle n’est pas efficace dans les applications à basse vitesse car la plage de réglage peut ne pas suffire.

Utiliser la compensation de régime si l’application nécessite les caractéristiques suivantes :

- vitesse exacte (la vitesse réelle de l’arbre correspond à la vitesse de référence) ;

- réglage précis de la vitesse jusqu’à 0 tr/min.

#### Activation de la chute PID

Pour activer la chute PID de vitesse :

- Faire fonctionner le variateur dans l’un des modes suivants :

   - ¢ Flux boucle fermée (paramètre 1-01 Principe Contrôle Moteur sur [3] Flux w/ motor feedb.

   - ¢ Flux sans capteur (paramètre 1-01 Principe Contrôle Moteur, [2] Flux ss retour).

- Faire fonctionner le variateur en mode vitesse (paramètre 1-00 Mode Config., option [0] Boucle ouverte ou [1] Boucle fermée).

- S’assurer que le paramètre 1-62 Comp. gliss. contient la valeur par défaut (0 %).

- S’assurer que tous les variateurs du système de répartition de couple utilisent la même référence de vitesse et le même signal de démarrage et d’arrêt.

- S’assurer que tous les variateurs du système de répartition de couple utilisent les mêmes réglages de paramètres.

<span id="page-220"></span>

- Régler la valeur du paramètre 7-01 Speed PID Droop.

**REMARQUE**

Ne pas utiliser de contrôle de surtension lorsque la fonction de chute PID est utilisée (sélectionner [0] Désactivé au paramètre 2-17 Contrôle Surtension).

**REMARQUE**

Si la référence de vitesse est inférieure à la valeur du paramètre 7-01 Speed PID Droop, le variateur règle le facteur de chute PID sur la référence de vitesse.

## 6.9.2 Compensation de régime

La fonction de compensation de régime vient s’ajouter à celle de chute PID de vitesse. Elle assure la répartition du couple à une décélération précise jusqu’à 0 tr/min. Cette fonction nécessite le câblage des signaux analogiques.

En compensation de régime, le variateur maître effectue un PID de vitesse normal sans chute. Les variateurs suiveurs utilisent la chute PID de vitesse, mais au lieu de réagir à leur propre charge, ils la comparent à la charge d’autres variateurs du système. Ils utilisent ensuite ces données comme entrée pour la chute PID de vitesse. Une configuration à source unique, dans laquelle le variateur maître envoie des informations sur le couple à tous les suiveurs, est limitée par le nombre de sorties analogiques disponibles sur le variateur maître. Il est possible d’utiliser un principe de cascade pour passer outre cette limitation, mais cela ralentit le contrôle et le rend moins précis. Le variateur maître fonctionne en mode vitesse. Le variateur suiveur fonctionne en mode vitesse avec compensation de régime. La fonction de compensation utilise les données de couple de l’ensemble des variateurs du système.

![](../_img/p0220-09.png){width=682px}

**Illustration 60: Concept de la compensation de régime**

<span id="page-221"></span>

L’illustration représente une configuration à une seule source dans laquelle le maître envoie le signal du couple à l’ensemble des suiveurs. Le nombre de sorties analogiques disponibles sur le maître limite cette configuration. Pour passer outre la limitation du nombre de sorties analogiques, utiliser un montage en cascade. Le montage en cascade ralentit le contrôle et le rend moins précis par rapport à la configuration utilisant des sorties analogiques.

## 6.9.3 7-0* PID vit.régul.

**REMARQUE**

Si des codeurs séparés sont utilisés, ajuster les paramètres liés à la rampe en fonction du rapport de démultiplication entre les deux codeurs.

#### 7-02 PID vit.gain P

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 1</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir gain proportionnel du contrôleur de vitesse. Le gain proportionnel amplifie l’erreur (c.-à-d. l’écart entre le signal de retour et la consigne). Ce paramètre est utilisé avec le paramètre 1-00 Mode Config. [0] Boucle ouverte et [1] Ctrl vit boucle fermée. Une régulation rapide est obtenue à une amplification élevée. L’accroissement de l’amplification déstabilise le process. Pour les valeurs avec quatre décimales, utiliser le paramètre 30-83 Speed PID Proportional Gain.

#### 7-03 PID vit.tps intég.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 1,0 à 20000 ms</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-4</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir le temps d’intégration du contrôleur de vitesse, qui détermine la durée mise par le contrôleur du PID interne pour corriger les erreurs. Plus l’erreur est importante, plus le gain augmente rapidement. Le temps d’intégration entraîne une temporisation du signal et donc une atténuation ; il peut être utilisé pour éliminer l’erreur de vitesse en état stable. Un temps d’intégration de courte durée se traduit par une régulation rapide, mais si cette durée est trop courte, le process devient instable. Un temps d’intégration excessivement long désactive l’action intégrale, entraînant des écarts importants par rapport à la référence souhaitée du fait que le régulateur process met trop de temps à réguler les erreurs. Ce paramètre est utilisé avec [0] Boucle ouverte et [1] Ctrl vit boucle fermée, réglé dans le paramètre 1-00 Mode Config.

#### 7-04 PID vit.tps diff.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 200 ms</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-4</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir le temps de dérivée du contrôleur de vitesse. Le différenciateur ne réagit pas à erreur constante. Il fournit un gain proportionnel à la vitesse de modification du retour vitesse. Plus l’erreur change rapidement, plus le gain du différenciateur est important. Le gain est proportionnel à la vitesse à laquelle l’erreur change. Lorsque ce paramètre est réglé sur 0, le différenciateur est désactivé. Ce paramètre est utilisé avec le paramètre 1-00 Mode Config., [1] Ctrl vit boucle fermée.

<span id="page-222"></span>

#### 7-05 PID vit.limit gain diff.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>5</td><td>Type de paramètre :</td><td>Plage, 1 à 20</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-1</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Régler la limite pour le gain différentiel fourni par le différenciateur. Envisager de limiter le gain à des fréquences supérieures. Par exemple, configurer une partie purement différentielle à faibles fréquences et une partie différentielle constante à fréquences élevées. Ce paramètre est utilisé avec le paramètre 1-00 Mode Config., [1] Ctrl vit boucle fermée.

#### 7-06 PID vit.tps filtre

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0,1 à 100 ms</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-4</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Un filtrage trop important peut détériorer la performance dynamique. Ce paramètre est utilisé avec le paramètre 1-00 Mode Config., [1] Boucle fermée et [2] Ctrl couple. Régler le temps de filtrage en flux sans capteur sur 3-5 ms.

Régler une constante de temps pour le filtre passe-bas de la commande de vitesse. Le filtre améliore la stabilité de l’état et atténue les oscillations du signal de retour. Cela présente un avantage en cas de forte perturbation du signal. Par exemple, en programmant une constante de temps (τ) de 100 ms, la fréquence d’arrêt du filtre passe-bas est égale à 1/0,1 = 10 RAD/s, correspondant à (10/2 x π) = 1,6 Hz. Le régulateur PID ne règle donc qu’un signal de retour dont la fréquence varie de moins de 1,6 Hz. Si la variation du signal de retour dépasse 1,6 Hz, le régulateur PID ne réagit pas. Réglages pratiques du paramètre 7-06 PID vit.tps filtre à partir du nombre d’impulsions par tour du codeur :

**Tableau 34: PID vit.tps filtre**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Codeur PPR</strong></td><td>Paramètre 7-06 PID vit.tps filtre <strong>[ms]</strong></td></tr>
<tr><td>512</td><td>10</td></tr>
<tr><td>1024</td><td>5</td></tr>
<tr><td>2048</td><td>2</td></tr>
<tr><td>4096</td><td>1</td></tr>
</table>
</div>

<span id="page-223"></span>

![](../_img/p0223-01.png){width=682px}

**Illustration 61: Signal de retour**

#### 7-08 Facteur d’anticipation PID vitesse

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 %</td><td>Type de paramètre :</td><td>Plage, 0 à 500 %</td></tr>
<tr><td>Process</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Le signal de référence contourne le contrôleur de vitesse de la valeur spécifiée. Cette fonction augmente la performance dynamique de la boucle de contrôle de la vitesse.

<span id="page-224"></span>
