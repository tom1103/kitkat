# 6.3.8 1-6* Proc.dépend. Réglage

### 1-60 Comp.charge à vit.basse

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>100 %</td><td>Type de paramètre :</td><td>Plage, 0 à 300 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Le paramètre 1-60 Comp.charge à vit.basse n’a d’effet que lorsque le paramètre 1-10 Construction moteur = [0] Asynchrone.

<span id="page-104"></span>

Saisir la valeur en % pour compenser la tension en fonction de la charge quand le moteur tourne à faible vitesse et obtenir une caractéristique U/f optimale. La taille du moteur détermine la plage de fréquences à laquelle ce paramètre est actif.

#### Taille du moteur [kW]

![](../../_img/p0104-03.png){width=689px}

![](../../_img/p0104-04.png){width=682px}

**Illustration 35: Comp.charge à vit.basse**

### 1-61 Compens. de charge à vitesse élevée

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>100 %</td><td>Type de paramètre :</td><td>Plage, 0 à 300 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Le paramètre 1-61 Compens. de charge à vitesse élevée n’a d’effet que lorsque le paramètre 1-10 Construction moteur = [0] Asynchrone.

Saisir la valeur en % pour compenser la tension en fonction de la charge quand le moteur tourne à vitesse élevée et obtenir la caractéristique U/f optimale. La taille du moteur détermine la plage de fréquences à laquelle ce paramètre est actif.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Taille du moteur</strong></th><th><strong>Inversion</strong></th></tr>
<tr><td>0,25 à 7,5 kW</td><td>&gt; 10 Hz</td></tr>
<tr><td>11 à 45 kW</td><td>&gt;5 Hz</td></tr>
<tr><td>55 à puissance maximaleHz taille kW</td><td>&gt;3 à 4</td></tr>
</table>
</div>

### 1-62 Comp. gliss.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 %</td><td>Type de paramètre :</td><td>Plage, -500 à 500 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

![](../../_img/p0104-14.png){width=701px}

<span id="page-105"></span>

**REMARQUE**

Le paramètre 1-62 Comp. gliss. n’a d’effet que lorsque le paramètre 1-10 Construction moteur = [0] Asynchrone.

Saisir la valeur en % de la compensation du glissement pour corriger les tolérances inhérentes à la valeur nM,N. La compensation du glissement se calcule automatiquement à partir de la vitesse nominale du moteur nM,N. La compensation du glissement est calculée automatiquement en utilisant la vitesse nominale du moteur nM,N.

### 1-63 Cste tps comp.gliss.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0,05 à 5 s</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Le paramètre 1-63 Cste tps comp.gliss. n’a d’effet que lorsque le paramètre 1-10 Construction moteur = [0] Asynchrone.

Saisir le temps de réaction de la compensation du glissement. Une valeur élevée se traduit par une réaction lente, une valeur basse par une réaction rapide. Allonger ce temps si des résonances interviennent à basses fréquences.

### 1-64 Amort. résonance

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 500 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Le _paramètre 1-64 Amort. résonance_ n’a d’effet que lorsque le _paramètre 1-10 Construction moteur_ = _[0] Asynchrone_ .

Saisir la valeur d’atténuation des résonances. Régler le paramètre 1-64 Amort. résonance et le paramètre 1-65 Tps amort.resonance pour éliminer les problèmes de résonance à haute fréquence. Pour réduire l’oscillation des résonances, augmenter la valeur du paramètre 1-64 Amort. résonance.

### 1-65 Tps amort.résonance

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>5 ms</td><td>Type de paramètre :</td><td>Plage, 1 à 50 ms</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Le paramètre 1-65 Tps amort.resonance n’a d’effet que lorsque le paramètre 1-10 Construction moteur = [0] Asynchrone.

Régler le paramètre 1-64 Amort. résonance et le paramètre 1-65 Tps amort.resonance pour éliminer les problèmes de résonance à haute fréquence. Saisir la constante de temps permettant une atténuation maximale.

<span id="page-106"></span>

### 1-66 Courant min. à faible vitesse

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 1 à 200 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Si le paramètre 40-50 Flux Sensorless Model Shift est réglé sur [0] Inactif, ce paramètre est ignoré.

Saisir le courant du moteur minimal à faible vitesse, voir le paramètre 1-53 Changement de modèle fréquence. L’augmentation de ce courant améliore le couple du moteur à basse vitesse. Le paramètre 1-66 Courant min. à faible vitesse est activé lorsque le paramètre 1-00 Mode Config. est réglé sur [0] Boucle ouverte uniquement. Le variateur fonctionne avec un courant constant pour des vitesses inférieures à 10 Hz. Pour des vitesses supérieures à 10 Hz, le modèle de flux du moteur dans le variateur contrôle le moteur. Le _paramètre 4-16 Mode moteur limite couple_ et/ou le _paramètre 4-17 Mode générateur limite couple_ règlent automatiquement le paramètre 1-66 Courant min. à faible vitesse. Le paramètre dont la valeur est la plus élevée règle le paramètre 1-66 Courant min. à faible vitesse. Le réglage de courant du paramètre 1-66 Courant min. à faible vitesse comprend la composante couple et la composante courant de magnétisation. **Exemple :** Régler le paramètre 4-16 Mode moteur limite couple à 100 % et le paramètre 4-17 Mode générateur limite couple à 60 %. Le paramètre 1-66 Courant min. à faible vitesse se règle automatiquement sur environ 127 %, selon la taille du moteur.

### 1-67 Type de charge

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Réglage par défaut :</td><td>[0] Charge passive</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Charge passive</td><td>Pour convoyeurs, ventilateurs et applications de pompage.</td></tr>
<tr><td>[1]</td><td>Charge active</td><td>Pour les applications de levage. Cette option permet au variateur d’accélérer à partir de 0 tr/min. Lorsque [1] Charge active est sélectionné, régler le paramètre 1-66 Courant min. à faible vitesse à un niveau correspondant au couple maximal.</td></tr>
</table>
</div>

1-68 Inertie min.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 kgm</td><td>Type de paramètre :</td><td>Plage, 0,0000<br>à10000,0000 kgm<sup>2</sup></td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-4</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Saisir l’inertie du moteur pour obtenir une meilleure valeur de couple et par conséquent une meilleure estimation du couple mécanique sur l’arbre. Disponible en principe de contrôle de flux uniquement.

### 1-69 Inertie maximale

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0000 à 10000,0000 kgm<sup>2</sup></td></tr>
</table>
</div>

<span id="page-107"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-4</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

**REMARQUE**

Ce paramètre ne peut pas être réglé lorsque le moteur est en marche.

L’inertie du système et le paramètre 7-08 Facteur d’anticipation PID vitesse sont utilisés pour calculer l’anticipation d’accélération du contrôleur du PID de vitesse. Une mesure automatique de l’inertie du système et le réglage de ce paramètre sont activés en réglant le paramètre sur 0. L’inertie du système est calculée après le premier cycle de fonctionnement avec des données suffisantes et le paramètre est défini automatiquement après l’arrêt. La fonction est uniquement active lorsque le paramètre 1-01 Principe Contrôle Moteur est réglé sur [2] Flux ss retour. Accélérer jusqu’à au moins la fréquence de changement de modèle (paramètre 1-53 Changement de modèle fréquence) + 10 Hz et décélérer pour produire un résultat. La mesure est possible en mode vitesse, position ou synchronisation.
