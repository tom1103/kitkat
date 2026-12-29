# 6.3.9 1-7* Réglages dém.

### 1-70 Mode de démarrage

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[1] Parking</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner le mode de démarrage. Cela permet d’initialiser la commande VVC+ pour le moteur fonctionnant librement précédemment. Les deux sélections estiment la vitesse et l’angle. Uniquement actif pour les moteurs PM et SynRM en mode VVC+.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Détection position rotor</td><td>Estime l’angle électrique du rotor et s’en sert comme point de départ. Sélection standard des applications d’automatisation.</td></tr>
<tr><td>[1]*</td><td>Parking</td><td>La fonction Parking applique un courant CC dans l’enroulement du stator et fait tourner le rotor jusqu’à sa position de zéro électrique (sélectionné généralement pour les applications HVAC). Le courant et le temps de parking sont configurés au paramètre 2-06 Courant de parking et au paramètre 2-07 Temps de parking.</td></tr>
<tr><td>[2]</td><td>Rotor det. w/parking</td><td>Combinaison de la détection du rotor et de la fonction de parking.</td></tr>
<tr><td>[4]</td><td>Rotor Detection II</td><td>Estime l’angle électrique du rotor en envoyant des impulsions d’essai. Si le moteur est redémarré en moins de 1,0 s, cette fonction effectue une deuxième mesure. Si un mouvement est détecté, la temporisation de démarrage est de 10 s maximum.</td></tr>
</table>
</div>

### 1-71 Retard démar.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>00 s</td><td>Type de paramètre :</td><td>Plage, 0 à 120 s</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-1</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<span id="page-108"></span>

Saisir la temporisation entre la commande de démarrage et le moment où le variateur alimente le moteur. Ce paramètre se rapporte à la fonction au démarrage sélectionnée au paramètre 1-72 Fonction au démar. Saisir la temporisation souhaitée avant de commencer l’accélération.

### 1-72 Fonction au démar.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[2] Roue libre</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner la fonction au démarrage pendant le retard du démarrage. Ce paramètre est lié au paramètre 1-71 Retard démar.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Maint./préch.mot. CC</td><td>Applique un courant de maintien CC (paramètre 2-00 I maintien/préchauff.CC) au moteur pendant le retard du démarrage.</td></tr>
<tr><td>[2]*</td><td>Roue libre</td><td>Moteur mis en roue libre pendant ce laps de temps (onduleur hors circuit).</td></tr>
</table>
</div>

### 1-73 Démarr. volée

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>–</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

**REMARQUE**

Cette fonction n’est pas recommandée pour les applications de levage. Pour les niveaux de puissance supérieurs à 55 kW, le mode flux doit être utilisé pour obtenir les meilleures performances.

**REMARQUE**

Pour obtenir les meilleures performances de démarrage à la volée, les données avancées du moteur, paramètres 1-30 Résistance stator (Rs) à 1-35 Réactance principale (Xh), doivent être correctes.

Cette fonction permet de rattraper un moteur en rotation libre, par exemple en roue libre en raison d’une chute de la tension réseau. Lorsque le paramètre 1-73 Démarr. volée est activé, le paramètre 1-71 Retard démar. est inactif. La recherche du sens du démarrage à la volée est associée au paramètre 4-10 Sens de rotation du moteur. [0] Sens horaire : le démarrage à la volée effectue la recherche dans le sens horaire. En cas d’échec, un freinage CC est effectué. [2] Les deux directions : le démarrage à la volée effectue d’abord la recherche dans le sens déterminé par la dernière référence (direction). S’il ne trouve pas la vitesse, il effectue la recherche dans l’autre sens. En cas d’échec, un freinage CC est activé dans le délai défini au paramètre 2-02 Temps frein CC. Le démarrage s’exécute ensuite à partir de 0 Hz.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Désactivé</td><td>Pas de fonction.</td></tr>
<tr><td>[1]</td><td>Activé</td><td>Activer après roue libre.</td></tr>
<tr><td>[2]</td><td>Toujours activé</td><td>Activer à chaque démarrage.</td></tr>
</table>
</div>

<span id="page-109"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[3]</td><td>Enabled ref. dir.</td><td>Activer après roue libre, recherche dans le sens de référence uniquement.</td></tr>
<tr><td>[4]</td><td>Enab. always ref. dir.</td><td>Activer à chaque démarrage, recherche dans le sens de référence uniquement.</td></tr>
<tr><td>[11]</td><td>v2 Enabled</td><td>Permettre un démarrage à la volée version 2, après roue libre.</td></tr>
<tr><td>[12]</td><td>v2 Enabled Always</td><td>Permettre un démarrage à la volée version 2, à chaque démarrage.</td></tr>
<tr><td>[13]</td><td>v2 Enabled Ref. Dir.</td><td>Permettre un démarrage à la volée version 2, après roue libre, recherche dans le sens de référence uniquement.</td></tr>
<tr><td>[14]</td><td>v2 Enab. Alw. Ref. Dir.</td><td>Permettre un démarrage à la volée version 2, OK à chaque démarrage, recherche dans le sens de référence uniquement.</td></tr>
</table>
</div>

### Démarrage à la volée utilisé dans les moteurs à magnétisation permanente

La fonction de démarrage à la volée utilisée pour les moteurs à magnétisation permanente repose sur une estimation de vitesse initiale. La vitesse est toujours estimée en premier après un signal de démarrage actif. Selon le réglage du paramètre 1-70 Mode de démarrage, les événements suivants se produisent :

Paramètre 1-70 Mode de démarrage = [0] Détection position rotor : Si l’estimation de la vitesse est supérieure à 0 Hz, le variateur rattrape le moteur à cette vitesse et reprend un fonctionnement normal. Sinon, le variateur estime la position du rotor et fonctionne ensuite normalement.

Paramètre 1-70 Mode de démarrage = [1] Parking : Une estimation de vitesse inférieure au réglage du paramètre 1-59 Fréq. test démarr. à la volée active la fonction Parking (voir le paramètre 2-06 Courant de parking et le paramètre 2-07 Temps de parking). Sinon, le variateur rattrape le moteur à cette vitesse et reprend un fonctionnement normal. Se reporter à pour les réglages conseillés.

Limites de courant du principe de démarrage à la volée utilisé pour les moteurs à magnétisation permanente :

- La plage de vitesses s’étend jusqu’à 100 % de la vitesse nominale ou de la vitesse d’affaiblissement de champ (la plus basse des deux).

- Un PMSM avec une FCEM élevée (> 300 VLL(rms)) et une forte inductance d’enroulement (> 10 mH) nécessite plus de temps pour réduire le courant de court-circuit à 0 et est susceptible de générer une erreur d’estimation.

- Le test de courant est limité à une plage de vitesses maximale de 300 Hz. Pour certaines unités, la limite est de 250 Hz ; toutes les unités de 200-240 V jusqu’à 2,2 kW (3,0 CV) inclus et toutes les unités de 380-480 V jusqu’à 4,0 kW (5,0 CV) inclus.

- Pour les applications à forte inertie (lorsque l’inertie de la charge est plus de 30 fois supérieure à l’inertie du moteur), utiliser une résistance de freinage pour éviter un arrêt pour surtension lors d’un engagement à haute vitesse de la fonction de démarrage à la volée.

### 1-77 Vit. max. démar. compress. [tr/mn]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à paramètre 4-13 Vit.mot., limite supér. [tr/min]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>67</td></tr>
<tr><td>Type de données :</td><td>Uint 16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Le paramètre 1-77 Vit. max. démar. compress. [tr/mn] n’a aucun effet lorsque le paramètre 1-10 Construction moteur = [1] PM, SPM non saillant.

<span id="page-110"></span>

Ce paramètre active le couple de démarrage élevé. Il s’agit d’une fonction qui ne tient pas compte de la limite de courant ni de la limite de couple pendant le démarrage du moteur. Le temps qui s’écoule depuis le signal de démarrage jusqu’à ce que la vitesse dépasse la vitesse définie dans ce paramètre devient une période de démarrage pendant laquelle la limite de courant et la limite du couple du moteur sont réglées à leur valeur maximale permise pour la combinaison variateur/moteur. Ce paramètre est normalement défini sur la même valeur que le paramètre 4-11 Vit. mot., limite infér. [tr/min]. Lorsque le réglage est 0, la fonction est inactive. Pendant cette période de démarrage, le paramètre 3-82 Tps rampe accél. démar. est actif pour permettre une accélération supplémentaire pendant le démarrage et pour minimiser le temps où le moteur fonctionne en dessous de la vitesse minimale de l’application. La durée qui s’écoule sans protection en termes de limite de courant et de limite de couple ne doit pas dépasser la valeur réglée au paramètre 1-79 Tps max. démar. comp. avant arrêt. Si la valeur du paramètre 1-79 Tps max. démar. comp. avant arrêt est dépassée, le variateur s’arrête avec l’ _alarme 18, Echec au démar_ . Lorsque cette fonction est activée pour obtenir un démarrage rapide, le paramètre 1-86 Arrêt vit. basse [tr/ min] est aussi activé pour protéger l’application d’un fonctionnement en deçà de la vitesse minimale du moteur, p. ex. quand il y a une limite de courant. Cette fonction autorise un couple de démarrage élevé et l’utilisation d’une rampe de démarrage rapide. Pour garantir la génération d’un couple élevé pendant le démarrage, saisir les valeurs appropriées de retard du démarrage/vitesse de démarrage/ courant de démarrage.

### 1-78 Vit. max. démar. compress. [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à paramètre 4-14 Vitesse moteur limite haute [Hz]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-1</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Le paramètre 1-78 Vit. max. démar. compress. [Hz] n’a aucun effet lorsque le paramètre 1-10 Construction moteur = [1] PM, SPM non saillant.

Ce paramètre active le couple de démarrage élevé. Il s’agit d’une fonction qui ne tient pas compte de la limite de courant ni de la limite de couple pendant le démarrage du moteur. Le temps qui s’écoule depuis le signal de démarrage jusqu’à ce que la vitesse dépasse la vitesse définie dans ce paramètre devient une période de démarrage pendant laquelle la limite de courant et la limite du couple du moteur sont réglées à leur valeur maximale permise pour la combinaison variateur/moteur. Ce paramètre est normalement défini sur la même valeur que le paramètre 4-11 Vit. mot., limite infér. [tr/min]. Lorsque le réglage est 0, la fonction est inactive. Pendant cette période de démarrage, le paramètre 3-82 Tps rampe accél. démar. est actif au lieu du paramètre 3-41 Temps d’accél. rampe 1 pour permettre une accélération supplémentaire au démarrage et minimiser le temps de fonctionnement du moteur en dessous de la vitesse min. de l’application. La durée qui s’écoule sans protection en termes de limite de courant et de limite de couple ne doit pas dépasser la valeur réglée au paramètre 1-79 Tps max. démar. comp. avant arrêt. Si la valeur du paramètre 1-79 Tps max. démar. comp. avant arrêt est dépassée, le variateur s’arrête avec l’ _alarme 18, Echec au démar_ . Lorsque cette fonction est activée pour obtenir un démarrage rapide, le paramètre 1-86 Arrêt vit. basse [tr/min] est aussi activé pour protéger l’application d’un fonctionnement en deçà de la vitesse minimale du moteur, p. ex. quand il y a une limite de courant. Cette fonction autorise un couple de démarrage élevé et l’utilisation d’une rampe de démarrage rapide. Pour garantir la génération d’un couple élevé pendant le démarrage, saisir les valeurs appropriées de retard du démarrage/vitesse de démarrage/courant de démarrage.

### 1-79 Tps max. démar. comp. avant arrêt

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>5 s</td><td>Type de paramètre :</td><td>Plage, 0 à 10 s</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-1</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<span id="page-111"></span>

**REMARQUE**

Le paramètre 1-79 Tps max. démar. comp. avant arrêt n’a aucun effet lorsque le paramètre 1-10 Construction moteur = [1] PM, SPM non saillant.

Le temps qui s’écoule entre le signal de démarrage et le moment où la vitesse dépasse la vitesse définie au paramètre 1-77 Vit. max. démar. compress. [tr/mn] ne doit pas dépasser le temps défini dans ce paramètre. Si le temps défini est dépassé, le variateur s’arrête avec l’alarme 18, Echec au démar. Toute durée définie au paramètre 1-71 Retard démar. pour utiliser une fonction au démarrage doit être exécutée dans la limite de temps.
