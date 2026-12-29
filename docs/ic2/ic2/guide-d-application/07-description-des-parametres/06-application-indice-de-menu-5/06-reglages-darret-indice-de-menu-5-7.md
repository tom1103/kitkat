# 7.6.6 Réglages d’arrêt (indice de menu 5.7)

### P 5.7.1 Fonction à l’arrêt

Utiliser ce paramètre pour sélectionner la fonction du variateur après un ordre d’arrêt ou lorsque la vitesse suit la rampe de décélération jusqu’au niveau défini au P 5.7.2 Vit. min. pour fonct. à l’arrêt [Hz].

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 [Roue libre]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>180</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Roue libre</td><td>Laisse le moteur en fonctionnement libre.</td></tr>
<tr><td>1</td><td>Tempo.maintien CC</td><td>Applique au moteur un courant continu de maintien (voir P 5.7.6 I maintien CC %).</td></tr>
</table>
</div>

<span id="page-169"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>3</td><td>Prémagnétisation</td><td>Crée un champ magnétique dans le moteur arrêté. Cela<br>permet au moteur de produire un couple rapidement selon les ordres (moteurs à induction uniquement). Cette fonction de prémagnétisation n’intervient pas au premier ordre de démarrage. Deux solutions différentes sont disponibles pour prémagnétiser la machine pour le premier ordre de démarrage :<br><strong>Solution 1 :</strong><br>• 1. Démarrer le variateur de fréquence avec une référence de 0 tr/min.<br>• 2. Attendre 2 à 4 constantes de temps du rotor (voir la formule suivante) avant d’augmenter la référence de vitesse.<br><strong>Solution 2 :</strong><br>• 1. Régler P 5.6.1 Temps de démarrage à vitesse nulle sur le temps de prémagnétisation (2-4 constantes de temps du rotor).<br>• 2. Régler P 5.6.2 Fonction au démar. sur [0] Maintien CC.<br>• 3. Régler l’amplitude du courant de maintien CC (P 5.7.6 I maintien CC %) pour qu’elle corresponde à Ipre-mag = Unom/(1,73 x Xh).<br>Exemples de constantes de temps du rotor = (Xh+X2)/(6,3*Fréq_nom*Rr) 1 kW = 0,2 s 10 kW = 0,5 s 100 kW = 1,7 s.</td></tr>
<tr><td>10</td><td>Roue libre avec arrêt réf. basse</td><td>Lorsqu’un ordre d’arrêt est donné ou qu’un ordre de démarrage est supprimé et que la référence est inférieure au P 5.7.2 Vit. min. pour fonct. à l’arrêt [Hz], le moteur est déconnecté du variateur.</td></tr>
<tr><td>11</td><td>Maintien CC avec arrêt réf. basse</td><td>Lorsqu’un ordre d’arrêt est donné ou qu’un ordre de démarrage est supprimé et que la référence est inférieure au P 5.7.2 Vit. min. pour fonct. à l’arrêt [Hz], le moteur est mis sous tension avec un courant de maintien CC (voir P 5.7.6 Courant maintien CC %).</td></tr>
</table>
</div>

### P 5.7.2 Vit. min. pour fonct. à l’arrêt [Hz]

Utiliser ce paramètre pour définir la fréquence de sortie à laquelle le P 5.7.1 Fonction à l’arrêt est activé.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0,0</td><td><strong>Type de paramètre :</strong></td><td>Plage (dépend de la taille)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>182</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.7.3 Temps de freinage CC

Régler la durée du courant de freinage CC défini au P 5.7.4 Courant frein CC %, une fois le freinage activé.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>10,0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0,0-60,0)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>202</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

<span id="page-170"></span>

### P 5.7.4 Courant frein CC %

Utiliser ce paramètre pour saisir une valeur de courant exprimée en % du courant nominal du moteur. Voir P 4.2.2.3 Courant nominal. Lorsque la vitesse est inférieure à la limite définie au P 5.7.5 Fréquence frein CC ou lorsque la fonction Frein NF-CC est active (dans le groupe de paramètres 9.4.1. Entrées digitales, définie sur [5] Frein NF-CC ; ou via le port série), un courant de freinage CC est appliqué sur un ordre d’arrêt. Voir P 5.7.3 Temps de freinage CC pour connaître la durée.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>50</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-150)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>201</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

**REMARQUE**

### MOTEUR EN SURCHAUFFE

La valeur maximale dépend du courant nominal du moteur. Pour éviter d’endommager le moteur à cause d’une surchauffe, ne pas faire fonctionner à 100 % pendant trop longtemps.

### P 5.7.5 Fréquence frein CC

Utiliser ce paramètre pour définir la vitesse d’application du frein CC afin d’activer le courant de freinage CC défini au P 5.7.4 Courant frein CC avec un ordre d’arrêt.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0,0</td><td><strong>Type de paramètre :</strong></td><td>Plage (dépend de la taille)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>204</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.7.6 I maintien CC %

Utiliser ce paramètre pour définir le courant de maintien en % du courant nominal du moteur (voir P 4.2.2.3 Courant nominal). Le paramètre permet de maintenir le fonctionnement du moteur (couple de maintien) ou de le préchauffer. Ce paramètre est actif si le maintien CC est sélectionné au P 5.6.2 Fonction au démar. comme [0] Tempo. maintien CC ou au P 5.7.1 Fonction à l’arrêt comme [1] Maintien/préchauf. mot. CC.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>50</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-160)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>200</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

**REMARQUE**

La valeur maximale dépend du courant nominal du moteur. Éviter un courant de 100 % pendant trop longtemps. sous peine d’endommager le moteur.

### P 5.7.7 Temps rampe arrêt rapide

Utiliser ce paramètre pour saisir le temps de rampe de décélération à arrêt rapide, c.-à-d. le temps de décélération de la vitesse nominale du moteur à 0 tr/min. S’assurer qu’aucune surtension consécutive ne se produit dans l’onduleur suite au fonctionnement en mode régénérateur du moteur nécessaire pour réaliser le temps de rampe de décélération donné. S’assurer également que le courant généré nécessaire pour effectuer le temps de rampe de décélération donné ne dépasse pas la limite de courant (définie au P 2.7.1 Limite de courant). Activer l’arrêt rapide à l’aide d’un signal sur une entrée digitale sélectionnée ou via le port de communication série.

<span id="page-171"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (0,01-3600,00)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>381</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint32</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>
