# 6.3.7 1-5* Proc.indép.charge

### 1-50 Magnétisation moteur à vitesse nulle

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>100 %</td><td>Type de paramètre :</td><td>Plage, 0 à 300 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Le paramètre 1-50 Magnétisation moteur à vitesse nulle n’a aucun effet lorsque le paramètre 1-10 Construction moteur = [1] PM, SPM non saillant.

Utiliser ce paramètre avec le paramètre 1-51 Magnétis. normale vitesse min [tr/min] pour obtenir une charge thermique différente sur le moteur lorsque celui-ci tourne à faible vitesse. Saisir une valeur en pourcentage du courant nominal de magnétisation. Si le réglage est trop bas, le couple sur l’arbre moteur peut être réduit.

![](../../_img/p0100-15.png){width=682px}

**Illustration 33: Magnétisation du moteur**

<span id="page-101"></span>

### 1-51 Magnétis. normale vitesse min [tr/min]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 10 à 300 tr/min</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>67</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Le paramètre 1-51 Magnétis. normale vitesse min [tr/min] n’a aucun effet lorsque le paramètre 1-10 Construction moteur = [1] PM, SPM non saillant.

Définir la fréquence requise pour un courant de magnétisation normal. Si la vitesse est réglée sur une valeur inférieure à la vitesse de glissement du moteur, le paramètre 1-50 Magnétisation moteur à vitesse nulle et le paramètre 1-51 Magnétis. normale vitesse min [tr/ min] n’ont aucune importance. Utiliser ce paramètre avec le paramètre 1-50 Magnétisation moteur à vitesse nulle.

### 1-52 Magnétis. normale vitesse min [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0,3 à 10,0 Hz</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-1</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Le paramètre 1-52 Magnétis. normale vitesse min [Hz] n’a aucun effet lorsque le paramètre 1-10 Construction moteur = [1] PM, SPM non saillant.

Définir la fréquence requise pour un courant de magnétisation normal. Le paramètre 1-50 Magnétisation moteur à vitesse nulle est inactif si la fréquence réglée est inférieure à la fréquence de glissement du moteur. Utiliser ce paramètre avec le paramètre 1-50 Magnétisation moteur à vitesse nulle.

### 1-53 Changement de modèle fréquence

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 4 à 18,0 Hz</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-1</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

**REMARQUE**

Ce paramètre ne peut pas être réglé lorsque le moteur est en marche.

**Changement du modèle de flux :** Saisir la valeur de la fréquence pour un changement entre deux modèles pour déterminer la vitesse du moteur. Choisir la valeur fondée sur les réglages du _paramètre 1-00 Mode Config._ et du _paramètre 1-01 Principe Contrôle Moteur_ . Voici les options disponibles :

- Commutation entre mode courant variable et modèle de flux 2.

- Pas de changement entre les modèles à basse vitesse si le _paramètre 40-50 Flux Sensorless Model Shift_ est réglé sur _[0] Inactif_ .

<span id="page-102"></span>

**Courant variable − modèle de flux − sans capteur :** Ce modèle est utilisé lorsque le _paramètre 1-00 Mode Config._ est réglé sur _[0] Boucle ouverte_ et que le _paramètre 1-01 Principe Contrôle Moteur_ est réglé sur _[2] Flux ss retour_ . En boucle ouverte vitesse en mode flux, la vitesse est déterminée à partir de la mesure instantanée. En dessous de fnorm x 0,1, le variateur fonctionne sur un modèle à courant variable. Audessus de fnorm x 0,125, le variateur fonctionne sur un modèle de flux.

![](../../_img/p0102-02.png){width=682px}

**Illustration 34: Paramètre 1-00 Mode Config. = [0] Boucle ouverte, Paramètre 1-01 Principe Contrôle Moteur = [2] Flux ss retour**

### 1-54 Réduct° tens° en affaiblisst de champ

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 V</td><td>Type de paramètre :</td><td>Plage, -50 à 100 V</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Int8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

La valeur de ce paramètre réduit la tension maximale disponible pour le flux du moteur en affaiblissement de champ, pour laisser plus de tension disponible pour le couple. Augmenter la valeur accroît le risque de décrochage à haute vitesse. Lorsque la tension est réduite en dessous de 0, la tension de sortie augmente et, à un moment donné, le contrôleur de courant est forcé dans la « Limite de tension ».

### 1-55 Caract. V/f - U

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 1000 V, tableau [6]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-1</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la tension à chaque point de fréquence pour former manuellement une caractéristique U/f correspondant au moteur. Les points de fréquence sont définis au paramètre 1-56 Caract. V/f - U. Ce paramètre est un paramètre de tableau [0-5] et est uniquement fonctionnel lorsque le paramètre 1-01 Principe Contrôle Moteur est réglé sur [0] U/f.

### 1-56 Caract. V/f - f

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 1000,0 V, tableau [6]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-1</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir les points de fréquence pour former manuellement une caractéristique U/f correspondant au moteur. La tension de chaque point est définie au paramètre 1-55 Caract. V/f - U. Ce paramètre est un paramètre de tableau [0-5] et est uniquement fonctionnel lorsque le paramètre 1-01 Principe Contrôle Moteur est réglé sur [0] U/f.

<span id="page-103"></span>

### 1-58 Courant impuls° test démarr. volée

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 200 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

**REMARQUE**

Ce paramètre n’est disponible qu’en VVC+.

**REMARQUE**

Ce paramètre est actif lorsque le paramètre 1-73 Démarr. volée est activé.

Règle le niveau de courant des impulsions d’essai de démarrage à la volée utilisées pour détecter le sens du moteur. 100 % signifie Im,n. Ajuster la valeur de façon qu’elle soit suffisamment importante pour éviter toute influence liée à du bruit, mais suffisamment basse pour éviter de nuire à la précision (le courant doit être capable de chuter à zéro avant l’impulsion suivante). Réduire cette valeur a pour effet de diminuer le couple généré. La valeur par défaut est de 30 % pour les moteurs asynchrones. Pour les moteurs PM, la valeur par défaut peut varier, mais un réglage général de 20 % est recommandé. Pour l’ajustement des moteurs PM, il faut régler la valeur de la FCEM et de l’inductance de l’axe d du moteur.

### 1-59 Fréq. test démarr. à la volée

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 500 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Le paramètre est actif lorsque le paramètre 1-73 Démarr. volée est activé. La plage de valeurs et la fonction dépendent du paramètre 1-10 Construction moteur : [0] Asynchrone : [0 à 500 %] Contrôle le pourcentage de la fréquence des impulsions utilisées pour détecter le sens du moteur. L’augmentation de cette valeur a pour effet de diminuer le couple généré. Dans ce mode, 100 % signifie 2 fois la fréquence de glissement. [1] PM non saillant et [2] PM, IPM saillant : [0-10 %] Ce paramètre définit la vitesse du moteur (en % de la vitesse nominale du moteur) en dessous de laquelle la fonction de parking (voir le paramètre 2-06 Courant de parking et le paramètre 2-07 Temps de parking) devient active. Ce paramètre est uniquement actif lorsque le paramètre 1-70 Mode de démarrage est réglé sur [1] Parking et uniquement après le démarrage du moteur.
