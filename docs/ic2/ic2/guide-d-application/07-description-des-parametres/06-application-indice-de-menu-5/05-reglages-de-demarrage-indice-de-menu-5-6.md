# 7.6.5 Réglages de démarrage (indice de menu 5.6)

### P 5.6.1 Temps de démarrage à vitesse nulle

Utiliser ce paramètre pour définir une temporisation du démarrage. Le variateur de fréquence démarre avec la sélection de la fonction au démarrage au P 5.6.2 Fonction au démar. Régler la durée précédant le début de l’accélération.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0,0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.0-25.5)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>171</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint8</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.6.2 Fonction au démar.

Utiliser ce paramètre pour sélectionner fonction au démarrage pendant retard du démarrage si une valeur non nulle est définie au P 5.6.1 Temps de démarrage à vitesse nulle.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>2 [Roue libre temporisé]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>172</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Tempo.maintien CC</td><td>Applique un courant de maintien CC (P 5.7.6 I maintien CC %) au moteur pendant la temporisation du démarrage.</td></tr>
<tr><td>1</td><td>Tempo.frein CC</td><td>Applique un courant de frein CC (P 5.7.4 Courant frein CC %) au moteur pendant la temporisation du démarrage.</td></tr>
<tr><td>2</td><td>Roue libre temporisé</td><td>Le moteur est mis en roue libre pendant cette temporisation du démarrage (onduleur hors circuit).</td></tr>
</table>
</div>

<span id="page-164"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>3</td><td>Vitesse de démarrage sens horaire</td><td>Possible uniquement avec VVC+. Indépendamment de la<br>valeur adoptée par le signal de référence, la fréquence de sortie correspond au réglage de la vitesse de démarrage au P 5.6.4 Vit.de dém. [Hz] et le courant de sortie au réglage du courant<br>de démarrage au P 5.6.5 Courant Démar. Cette fonction est généralement utilisée dans des applications de levage sans contrepoids et particulièrement dans des applications équipées d’un moteur avec induit conique, où le démarrage se fait dans le sens horaire, suivi d’une rotation dans le sens de référence.</td></tr>
<tr><td>4</td><td>Fonction horizontale</td><td>Possible uniquement avec VVC+. Pour obtenir la fonction indiquée aux paramètres P 5.6.4 Vit.de dém. [Hz] et P 5.6.5 Courant Démar. pendant la temporisation du démarrage. Le moteur tourne dans le sens de référence. Si le signal de référence est égal à 0, le P 5.6.4 Vit.de dém. [Hz] est ignoré et la fréquence de sortie est égale à 0. Le courant de sortie correspond au réglage du courant de démarrage au P 5.6.5 Courant Démar.</td></tr>
<tr><td>5</td><td>VVC+/Flux sens hor.</td><td>Le courant de démarrage est calculé automatiquement. Cette fonction utilise la vitesse de démarrage pendant le retard de démarrage.</td></tr>
</table>
</div>

### P 5.6.3 Activer démarrage à la volée

Utiliser ce paramètre pour commander la fonction de démarrage à la volée. Cette fonction permet de rattraper un moteur, à la volée, p. ex. à cause d’une panne de courant.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 [Désactivé]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>173</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Désactivé</td><td>Pas de fonction.</td></tr>
<tr><td>1</td><td>Activé</td><td>Permettre au variateur de fréquence de rattraper et de contrôler un moteur qui tourne à vide. Lorsque le P 5.6.3 Activer démarrage à la volée est activé, les paramètres P 5.6.1 Temps de démarrage à vitesse nulle et P 5.6.2 Fonction au démar. ne fonctionnent pas.</td></tr>
<tr><td>2</td><td>Toujours activé</td><td>Permettre un démarrage à la volée à chaque ordre de démarrage.</td></tr>
<tr><td>3</td><td>Sens de référence activé</td><td>Permettre au variateur de fréquence de rattraper et de contrôler un moteur qui tourne à vide. La recherche s’effectue uniquement dans le sens de référence.</td></tr>
<tr><td>4</td><td>Sens de référence toujours activé</td><td>Permettre un démarrage à la volée à chaque ordre de démarrage. La recherche s’effectue uniquement dans le sens de référence.</td></tr>
</table>
</div>

<span id="page-165"></span>

### P 5.6.4 Vit.de dém. [Hz]

Utiliser ce paramètre pour définir la vitesse de démarrage du moteur. Après signal de démarrage, la fréquence de sortie se cale sur la valeur définie. Ce paramètre peut être utilisé pour les applications de déplacement vertical (p. ex. rotor conique). Régler la fonction au démarrage au P 5.6.2 Fonction au démar. sur [3] Vitesse de démarrage sens horaire, [4] Fonction horizontale ou [5] VVC+/Flux sens hor., puis définir une temporisation du démarrage au P 5.6.1 Temps de démarrage à vitesse nulle.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (0,0-500,0)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>175</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.6.5 Courant Démar.

Utiliser ce paramètre pour définir le courant de boost du moteur. Certains moteurs, comme les moteurs à rotor conique p. ex., exigent un courant ou une vitesse de démarrage supplémentaire pour désengager le rotor. Pour cela, définir le courant requis au P 5.6.5 Courant Démar. Régler la vitesse de démarrage à l’aide du P 5.6.4 Vit.de dém. [Hz]. Régler le P 5.6.2 Fonction au démar. sur [3] Vitesse de démarrage sens horaire ou [4] Fonction horizontale, puis définir une temporisation du démarrage au P 5.6.1 Temps de démarrage à vitesse nulle.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (0,00-1000,00)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>176</td><td><strong>Unité :</strong></td><td>A</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint32</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.6.6 Suralimentation du courant de décrochage

Utiliser ce paramètre pour définir la suralimentation du courant de décrochage. Le variateur de fréquence fournit un courant supérieur aux niveaux de courant normaux afin d’améliorer la capacité de couple de décrochage.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 [Inactif]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>422</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th></tr>
<tr><td>0</td><td>Inactif</td></tr>
<tr><td>1</td><td>Actif</td></tr>
</table>
</div>

### P 5.6.7 Vit. max. démar. [Hz]

Utiliser ce paramètre pour permettre un couple de démarrage élevé. Le temps qui s’écoule entre le signal de démarrage et le moment où la vitesse dépasse la vitesse définie dans ce paramètre devient une période de démarrage. Pendant la période de démarrage, la limite de courant et la limite de couple moteur sont réglées à leur valeur maximale pour la combinaison variateur de fréquence/moteur. Définir la valeur de paramètre sur 0 pour désactiver la fonction.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0,0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0,0-500,00)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>178</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
</table>
</div>

![](../../_img/p0165-15.png){width=720px}

<span id="page-166"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.6.8 Tps max. démar. avant arrêt

Utiliser ce paramètre pour définir le temps de démarrage maximal. Le temps qui s’écoule entre le signal de démarrage et le moment où la vitesse dépasse la vitesse définie au P 5.6.7 Vit. max. démar. [Hz] ne doit pas dépasser le temps défini dans ce paramètre. Sinon, le variateur de fréquence s’arrête avec le défaut 18, Échec au démar.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>5,0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0,0-10,0)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>179</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint8</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.6.9 Tps rampe accél. démar.

La rampe d’accélération de démarrage est le temps d’accélération nécessaire pour passer de 0 tr/min à la vitesse nominale du moteur définie sous P4.2.2.5 Vitesse nominale quand le couple de démarrage élevé est actif.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>15,00</td><td><strong>Type de paramètre :</strong></td><td>Plage (0,01-3600,00)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>382</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint32</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.6.11 Sync. mode démar. moteur

Utiliser ce paramètre pour sélectionner le mode de démarrage du moteur. Cela permet d’initialiser la commande VVC+ pour le moteur fonctionnant librement précédemment. Ce paramètre est actif pour les moteurs en VVC+ uniquement si le moteur est arrêté (ou tourne à faible vitesse).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 [Détection rotor]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>170</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

<span id="page-167"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Détection position rotor</td><td>Estime l’angle électrique du rotor et s’en sert comme point de départ. Il s’agit de la sélection standard pour les applications Automation Drive. Si le démarrage à la volée détecte que le moteur tourne à faible vitesse ou est arrêté, le variateur peut détecter la position du rotor (l’angle) et démarrer le moteur à partir de cet angle.</td></tr>
<tr><td>1</td><td>Parking</td><td>La fonction Parking applique un courant CC dans l’enroulement du stator et fait tourner le rotor jusqu’à sa position de zéro électrique. Cette sélection s’applique généralement aux applications de pompe et de ventilateur. Si le démarrage à la volée détecte que le moteur tourne à faible vitesse ou est arrêté, le variateur envoie un courant CC pour stationner le moteur à un angle puis démarrer le moteur à partir de cette position.</td></tr>
<tr><td>3</td><td>Dernière position du rotor</td><td>Cette option exploite la dernière position du rotor à l’arrêt et permet un démarrage rapide. Elle n’est utilisée qu’en cas d’arrêt contrôlé, le variateur enregistre la dernière position du rotor à l’arrêt et démarre le moteur directement sans détecter le rotor<br>et calculer l’angle. En cas d’arrêt non contrôlé et de cycle de puissance, le variateur doit détecter la position du rotor. Cette option peut être utilisée pour une application à redémarrage rapide. Le démarrage peut échouer si la position du rotor a été modifiée.</td></tr>
</table>
</div>

### P 5.6.12 Sync. courant détection moteur %

Utiliser ce paramètre pour ajuster l’amplitude de l’impulsion d’essai pendant la détection de position au démarrage. Régler ce paramètre pour améliorer la mesure de position.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>100</td><td><strong>Type de paramètre :</strong></td><td>Plage (dépend de la taille)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>146</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.6.13 Sync. temps de parking moteur

Utiliser ce paramètre pour définir la durée du courant de parking définie au P 5.6.14 Sync. courant de parking moteur %, une fois activé.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>3,0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0,1-60,0)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>207</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.6.14 Sync. courant de parking moteur %

Utiliser ce paramètre pour définir le courant en % du courant nominal du moteur, défini à l’aide du 4.2.2.3 Courant nominal. Utilisé lorsque [1] Parking est sélectionné au P 5.6.11 Sync. mode démar. moteur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>100</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-150)</td></tr>
</table>
</div>

<span id="page-168"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Numéro de paramètre :</strong></td><td>206</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.6.15 Sync. tps couple dém. élevé [s]

Utiliser ce paramètre pour définir le temps de couple de démarrage élevé pour un moteur PM en mode VVC+.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (0,00-60,00)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>3020</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.6.16 Sync. courant couple dém. élevé [%]

Utiliser ce paramètre pour définir le courant de couple de démarrage élevé pour un moteur PM en mode VVC+.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (0,0-200,0)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>3021</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint 32</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>
