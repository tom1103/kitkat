# 6.20.3 20-2* Retour/consigne

Ce groupe de paramètres permet de définir le mode d’utilisation des 3 signaux de retour éventuels par le contrôleur du PID pour contrôler la fréquence de sortie du variateur. Ce groupe de paramètres permet également de mémoriser les 3 références de consigne internes.

### 20-20 Fonction de retour

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[3] Minimum</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre détermine le mode d’utilisation des trois formes possibles de signal de retour pour contrôler la fréquence de sortie du variateur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Somme</td><td>Configure le contrôleur du PID pour qu’il utilise la somme de retour 1, retour 2 et retour 3 comme signal de retour.<br>REMARQUE : Régler les signaux de retour non utilisés sur [0] Pas de fonction dans :<br>• Paramètre 20-00 Source retour 1<br>• Paramètre 20-02 Feedback 2 Source<br>• Paramètre 20-06 Source retour 3<br>La somme de la consigne 1 et des autres références activées (voir le groupe de paramètres 3-1* Consignes) est utilisée comme la référence de consigne du contrôleur du PID.</td></tr>
<tr><td>[1]</td><td>Différence</td><td>Configure le contrôleur du PID pour qu’il utilise la différence entre retour 1 et retour 2 comme signal de retour. Retour 3 n’est pas utilisé avec cette sélection. Seule la consigne 1 est utilisée. La somme de la consigne 1 et des autres références activées est utilisée comme la référence de consigne du contrôleur du PID.</td></tr>
</table>
</div>

<span id="page-454"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[2]</td><td>Moyenne</td><td>Configure le contrôleur du PID pour qu’il utilise la moyenne de retour 1, retour 2 et retour 3 comme signal de retour.<br>REMARQUE : Régler les signaux de retour non utilisés sur [0] Pas de fonction dans :<br>• Paramètre 20-00 Source retour 1<br>• Paramètre 20-02 Feedback 2 Source<br>• Paramètre 20-06 Source retour 3<br>La somme de la consigne 1 et des autres références activées est utilisée comme la référence de consigne du contrôleur du PID.</td></tr>
<tr><td>[3]*</td><td>Minimum</td><td>Configure le contrôleur du PID pour qu’il compare retour 1, retour 2 et retour 3. Le contrôleur du PID utilise la valeur la plus basse comme signal de retour.<br>REMARQUE : Régler les signaux de retour non utilisés sur [0] Pas de fonction dans :<br>• Paramètre 20-00 Source retour 1<br>• Paramètre 20-02 Feedback 2 Source<br>• Paramètre 20-06 Source retour 3<br>Seule la consigne 1 est utilisée. La somme de la consigne 1 et<br>des autres références activées est utilisée comme la référence de consigne du contrôleur du PID.</td></tr>
<tr><td>[4]</td><td>Maximum</td><td>Configure le contrôleur du PID pour qu’il compare retour 1, retour 2 et retour 3. Le contrôleur du PID utilise la valeur la plus haute comme signal de retour.<br>REMARQUE : Régler les signaux de retour non utilisés sur [0] Pas de fonction dans :<br>• Paramètre 20-00 Source retour 1<br>• Paramètre 20-02 Feedback 2 Source<br>• Paramètre 20-06 Source retour 3<br>Seule la consigne 1 est utilisée. La somme de la consigne 1 et<br>des autres références activées est utilisée comme la référence de consigne du contrôleur du PID.</td></tr>
</table>
</div>

<span id="page-455"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[5]</td><td>Min consigne multiple</td><td>Configure le contrôleur du PID pour qu’il calcule la différence entre retour 1 et consigne 1, retour 2 et consigne 2 et retour 3<br>et consigne 3. Il utilise la paire retour/consigne dans laquelle<br>le retour est le plus bas par rapport à sa référence de consigne correspondante. Si tous les signaux de retour sont supérieurs à leurs consignes correspondantes, le contrôleur du PID utilise la paire retour/consigne avec la différence la plus basse entre les deux.<br>REMARQUE : Régler les signaux de retour non utilisés sur [0] Pas de fonction dans :<br>• Paramètre 20-00 Source retour 1<br>• Paramètre 20-02 Feedback 2 Source<br>• Paramètre 20-06 Source retour 3<br>Chaque référence de consigne est la somme de sa valeur de paramètre respective et des autres références activées.</td></tr>
<tr><td>[6]</td><td>Max consigne multiple</td><td>Configure le contrôleur du PID pour qu’il calcule la différence entre retour 1 et consigne 1, retour 2 et consigne 2 et retour<br>3 et consigne 3. Il utilise le couple signal de retour/consigne<br>dans lequel le signal de retour est le plus élevé par rapport à<br>sa référence de consigne correspondante. Si tous les signaux<br>de retour sont inférieurs à leurs consignes correspondantes,<br>le contrôleur du PID utilise la paire retour/consigne avec la différence la plus basse entre les deux.<br>REMARQUE : Régler les signaux de retour non utilisés sur [0] Pas de fonction dans :<br>• Paramètre 20-00 Source retour 1<br>• Paramètre 20-02 Feedback 2 Source<br>• Paramètre 20-06 Source retour 3<br>Chaque référence de consigne est la somme de sa valeur de paramètre respective et des autres références activées.</td></tr>
</table>
</div>

Le contrôleur du PID utilise le retour résultant de la fonction sélectionnée au paramètre 20-20 Fonction de retour pour contrôler la fréquence de sortie du variateur. Ce retour peut également être :

- Affiché sur l’écran du variateur.

- Utilisé pour contrôler une sortie analogique d’un variateur.

- Transmis sur plusieurs protocoles de communication série.

Le variateur peut être configuré pour gérer des applications multizones. Deux applications de ce type sont prises en charge :

- Multizones, une seule consigne

- Multizones, multiconsignes

Les exemples 1 et 2 montrent la différence entre les deux applications.

<span id="page-456"></span>

**Exemple 1 – Multizones, une seule consigne**

Dans un immeuble de bureaux, un système VLT® HVAC Drive à volume d’air variable (VAV) doit garantir une pression minimum dans les zones VAV sélectionnées. En raison de pertes de pression variables dans chaque conduit, la pression de chaque zone VAV ne peut pas être considérée comme identique. La pression minimum requise est cependant la même pour toutes les zones VAV. Cette méthode de commande peut être configurée en réglant le paramètre 20-20 Fonction de retour sur [3] Minimum et en saisissant la pression souhaitée au paramètre 20-21 Consigne 1. Si un retour est inférieur à la consigne, le contrôleur du PID augmente la vitesse du ventilateur. Si tous les retours sont supérieurs à la consigne, le contrôleur du PID réduit la vitesse du ventilateur.

![](../../_img/p0456-03.png){width=682px}

**Illustration 80: Exemple, multizones, une seule consigne**

**Exemple 2, multizones, multiconsignes**

L’exemple précédent illustre l’utilisation de la commande multizones, une seule consigne. Si les zones nécessitent des pressions différentes dans chaque zone VAV, chaque consigne peut être spécifiée aux

- paramètre 20-21 Consigne 1

- paramètre 20-22 Consigne 2

- paramètre 20-23 Consigne 3

En sélectionnant [5] Min consigne multiple au paramètre 20-20 Fonction de retour, le contrôleur du PID augmente la vitesse du ventilateur si l’un des retours est inférieur à sa consigne. Si tous les retours sont supérieurs à leurs consignes individuelles, le contrôleur du PID réduit la vitesse du ventilateur.

### 20-21 Consigne 1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 ProcessCtrlUnit</td><td>Type de paramètre :</td><td>Plage, -999999,999 à 999999,999 ProcessCtrlUnit</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

La consigne saisie dans ce paramètre est ajoutée à toutes les autres références activées.

La consigne 1 est utilisée en mode de boucle fermée pour saisir une référence de consigne utilisée par le contrôleur du PID du variateur.

<span id="page-457"></span>

### 20-22 Consigne 2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 ProcessCtrlUnit</td><td>Type de paramètre :</td><td>Plage, -999999,999 à 999999,999 ProcessCtrlUnit</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

La consigne saisie dans ce paramètre est ajoutée à toutes les autres références activées.

La consigne 2 est utilisée en mode de boucle fermée pour saisir une référence de consigne utilisée par le contrôleur du PID du variateur.

### 20-23 Consigne 3

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 ProcessCtrlUnit</td><td>Type de paramètre :</td><td>Plage, -999999,999 à 999999,999 ProcessCtrlUnit</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

La consigne saisie dans ce paramètre est ajoutée à toutes les autres références activées.

La consigne 3 est utilisée en mode de boucle fermée pour saisir une référence de consigne utilisée par le contrôleur du PID du variateur.
