# 6.20.7 20-8* Régl. basiq. PID

Ce groupe de paramètres permet de configurer l’exploitation de base du contrôleur du PID, y compris :

- Réponse au retour supérieure ou inférieure à la consigne.

- Vitesse à laquelle le contrôleur commence à fonctionner.

- Lorsque le contrôleur indique que le système a atteint la consigne.

### 20-81 Contrôle normal/inversé PID

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Normal</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Normal</td><td>La fréquence de sortie du variateur diminue lorsque le retour<br>est supérieur à la référence de consigne. Ce comportement<br>est courant pour les applications de pompe et de ventilateur à alimentation pressostatique.</td></tr>
<tr><td>[1]</td><td>Inverse</td><td>La fréquence de sortie du variateur augmente lorsque le retour est supérieur à la référence de consigne. Ce comportement est courant pour les applications de refroidissement à commande de température, telles que les tours de refroidissement.</td></tr>
</table>
</div>

<span id="page-466"></span>

### 20-82 Vit.dém. PID [tr/mn]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à par. 4-13 [tr/min]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>67</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Ce paramètre est uniquement visible si le paramètre 0-02 Unité vit. mot. est réglé sur [0] Tr/min.

Au premier démarrage du variateur, celui-ci accélère d’abord jusqu’à sa fréquence de sortie en mode boucle ouverte, conformément à la rampe d’accélération active. Lorsque la fréquence de sortie programmée est atteinte, le variateur passe automatiquement en mode boucle fermée et le contrôleur du PID commence à fonctionner. Ce réglage est utile dans les applications qui nécessitent une accélération rapide à une vitesse minimum au démarrage.

### 20-83 Vit.de dém. PID [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à par. 4-14 [Hz]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-1</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Ce paramètre est uniquement visible si le paramètre 0-02 Unité vit. mot. est réglé sur [1] Hz.

Au premier démarrage du variateur, celui-ci accélère d’abord jusqu’à sa fréquence de sortie en mode boucle ouverte, conformément à la rampe d’accélération active. Lorsque la fréquence de sortie programmée est atteinte, le variateur passe automatiquement en mode boucle fermée et le contrôleur du PID commence à fonctionner. Ce réglage est utile dans les applications qui nécessitent une accélération rapide à une vitesse minimum au démarrage.

### 20-84 Largeur de bande sur réf.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>5 %</td><td>Type de paramètre :</td><td>Plage, 0 à 200 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Lorsque la différence entre le retour et la référence de consigne est inférieure à la valeur de ce paramètre, l’affichage du variateur indique _F.sur réf_ . Cet état peut être communiqué en externe en programmant la fonction d’une sortie digitale sur [8] F.sur réf/pas avert. De plus, pour la communication série, le bit d’état Sur réf du mot d’état du variateur est élevé (valeur = 1). La _Largeur de bande sur réf._ est calculée en pourcentage de la référence de consigne.
