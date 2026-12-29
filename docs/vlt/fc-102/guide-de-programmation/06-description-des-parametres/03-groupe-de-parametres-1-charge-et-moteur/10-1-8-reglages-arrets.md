# 6.3.10 1-8* Réglages arrêts

### 1-80 Fonction à l’arrêt

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Roue libre</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner la fonction du variateur après une commande d’arrêt ou après décélération de la vitesse jusqu’aux réglages effectués dans le paramètre 1-81 Vit. min. pour fonct. à l’arrêt [tr/min]. Les sélections disponibles dépendent du paramètre 1-10 Construction moteur :

- [0] Asynchrone :

   - ¢ [0] Roue libre

   - ¢ [1] DC hold

   - ¢ [2] Test moteur, avertis.

   - ¢ [6] Test moteur, alarme

- [1] PM, SPM non saillant :

   - ¢ [0] Roue libre

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Roue libre</td><td>Laisse le moteur en fonctionnement libre. Le moteur est déconnecté du variateur.</td></tr>
<tr><td>[1]</td><td>Maint./préch.mot. CC</td><td>Applique au moteur un courant de maintien CC (voir le paramètre 2-00 I maintien/préchauff.CC).</td></tr>
<tr><td>[2]</td><td>Test moteur, avertis.</td><td>Le variateur émet un avertissement s’il manque une ou plusieurs phases moteur.</td></tr>
<tr><td>[6]</td><td>Test moteur, alarme</td><td>Le variateur émet une alarme s’il manque une ou plusieurs phases moteur.</td></tr>
</table>
</div>

### 1-81 Vit. min. pour fonct. à l’arrêt [tr/min]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 600 tr/min</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>67</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Régler la vitesse à laquelle le paramètre 1-80 Fonction à l’arrêt doit être activé.

<span id="page-112"></span>

### 1-82 Vit. min. pour fonct. à l’arrêt [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 20,0 Hz</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-1</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Régler la fréquence de sortie à laquelle le paramètre 1-80 Fonction à l’arrêt est activé.

### Arrêt à vitesse moteur limite basse

Au paramètre 4-11 Vit. mot., limite infér. [tr/min] et au paramètre 4-12 Vitesse moteur limite basse [Hz], il est possible de définir une vitesse minimale pour le moteur afin d’assurer une distribution d’huile correcte. Dans certains cas, p. ex. en fonctionnement en limite de courant en raison d’un défaut au niveau du compresseur, la vitesse de sortie du moteur peut descendre en dessous de la limite basse de vitesse moteur. Pour éviter tout dégât du compresseur, il est possible de régler une limite d’arrêt. Si la vitesse du moteur chute en dessous de cette limite, le variateur s’arrête et émet une alarme (A49). Le reset aura lieu conformément à la fonction sélectionnée au paramètre 14-20 Mode reset.

Si l’arrêt doit avoir lieu à une vitesse exacte (tr/min), régler le paramètre 0-02 Unité vit. mot. sur Tr/min et utiliser la compensation du glissement, qui peut être définie au paramètre 1-62 Comp. gliss.

**REMARQUE**

Pour obtenir la meilleure précision possible avec la compensation du glissement, effectuer une adaptation automatique au moteur (AMA). Activer l’AMA dans le paramètre 1-29 Adaptation auto. au moteur (AMA).

**REMARQUE**

L’arrêt n’est pas actif en cas d’utilisation d’une commande d’arrêt normale ou en roue libre.

### 1-86 Arrêt vit. basse [tr/min]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à paramètre 4-13 Vit.mot., limite supér. [tr/min]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>67</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Ce paramètre est uniquement disponible si le paramètre 0-02 Unité vit. mot. est réglé sur [11] Tr/min.

Saisir la limite basse correspondant à la vitesse du moteur à laquelle le variateur s’arrête. Si la valeur est 0, la fonction n’est pas active. Si à tout moment après le démarrage (ou pendant un arrêt), la vitesse chute en dessous de la valeur de ce paramètre, le variateur s’arrête avec l’ _alarme 49, Limite Vit_ .

### 1-87 Arrêt vit. basse [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à paramètre 4-14 Vitesse moteur limite haute [Hz]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-1</td></tr>
</table>
</div>

<span id="page-113"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Ce paramètre est uniquement disponible si le paramètre 0-02 Unité vit. mot. est réglé sur [1] Hz.

Saisir la limite basse correspondant à la vitesse du moteur à laquelle le variateur s’arrête. Si la valeur est 0, la fonction n’est pas active. Si à tout moment après le démarrage (ou pendant un arrêt), la vitesse chute en dessous de la valeur de ce paramètre, le variateur s’arrête avec l’ _alarme 49, Limite Vit_ .
