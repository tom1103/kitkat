# 6.6.13 Commande de frein mécanique (indice de menu 5.12)

## 6.6.13.1 Vue d’ensemble de la commande de frein mécanique

Cette fonction contrôle l’ouverture et la fermeture du frein mécanique et assure une transition fluide de la charge entre le variateur et le frein mécanique. Le frein mécanique maintient la charge lorsque le variateur est à l’arrêt. Le frein mécanique peut être fermé ou desserré en contrôlant le couple, la vitesse et la position. Cette fonctionnalité prend en charge les types de charge suivants :

- **Charge unidirectionnelle :** Généralement utilisée dans les cas de figure où la charge se déplace dans le même sens, comme dans les applications de convoyeurs, de treuils ou de ponts roulants.

- **Charge bidirectionnelle :** Généralement utilisée dans les cas de figure où le sens de la charge est inconnu au démarrage, par exemple dans les applications chariot élévateur.

La commande de frein mécanique prend en charge les fonctions suivantes :

- 2 voies pour le signal de retour du frein mécanique afin d'assurer une plus grande protection contre les comportements imprévus suite à une rupture de câble.

- Surveillance du signal de retour du frein mécanique tout au long du cycle. Cela permet de protéger le frein mécanique, en particulier si plusieurs variateurs sont raccordés au même arbre.

- L'absence de rampe d'accélération jusqu'au signal de retour confirme que le frein mécanique est ouvert.

- Contrôle de charge amélioré à l'arrêt. Si la valeur de temporisation est trop faible, un avertissement est émis et le couple ne peut pas suivre une rampe de décélération.

- La transition lorsque le moteur reprend la charge du frein peut être configurée. Il est possible d’augmenter la valeur du paramètre Release Bandwidth pour minimiser le mouvement.

Pour parvenir à une transition en douceur, passer de la commande de vitesse à la commande de position pendant le changement.

#### Démarrage avec frein mécanique

- Le moteur doit être amorcé en appliquant progressivement un couple de maintien contre le frein, de sorte que l’étape de couple soit minimisée lorsque le frein est desserré.

- Lorsque le couple configuré est appliqué et que le temps d’amorçage est écoulé, le frein est desserré. Le couple et le temps d’amorçage sont définis via les paramètres 5.12.2.2 Brake Priming Torque et 5.12.2.4 Brake Priming Time. Après l’amorçage, le frein est desserré.

- Il existe une temporisation physique entre le desserrage électrique du frein et le desserrage physique du frein. C’est ce que l’on appelle le délai de déclenchement du frein, défini via le paramètre 5.12.2.6 Brake Release Time. Lorsque cela se produit, la charge est transférée instantanément du frein mécanique vers le moteur.

#### Arrêt avec frein mécanique

- Au moment de l’arrêt, la commande de frein mécanique surveille la vitesse du moteur et effectue une rampe de décélération jusqu’à la vitesse 0 pour fermer le frein.

- Lorsque la vitesse de fermeture est atteinte, le frein s’active et le moteur se maintient à une vitesse nulle tandis que le frein se referme.

- Lorsque le frein est fermé, le couple suit une rampe de décélération jusqu’à 0, déplaçant progressivement la charge du moteur vers le frein.

Les images suivantes représentent les différentes fonctions de la commande de frein mécanique.

<span id="page-243"></span>

![](../../_img/p0243-02.png){width=682px}

*Illustration 76: Commande de frein mécanique sans maintien*

**Illustration 77: Commande de frein mécanique avec maintien**

Les caractéristiques suivantes font partie de la commande de frein mécanique :

- **Contrôle par :** Commande de frein via une sortie digitale et un relais.

- **Optimisation :** S’adapte automatiquement à la construction du moteur et au principe de contrôle.

- **Signal de retour :** Prend en charge le retour de freinage numérique pour les boucles ouverte et fermée, ce qui permet d’assurer un contrôle et une surveillance plus rapidement.

- Configuration utilisateur de la commande de frein mécanique via les paramètres.

   - ¢ Entrées digitales pour retour de freinage

   - ¢ Temporisations pour l’ouverture et la fermeture en cas d’utilisation du retour de freinage

   - ¢ Sortie digitale/relais pour le frein mécanique

<span id="page-244"></span>

- ¢ Temps et sens du couple appliqué pour l’engagement ou le désengagement du frein mécanique

- ¢ Temps d’ouverture et de fermeture du frein mécanique

- ¢ Délai de maintien

- ¢ Vitesse de fermeture du frein

- ¢ Tempo. amorçage

**REMARQUE :** La commande de frein mécanique fonctionne en mode FVC+.

## 6.6.13.2 État Commande frein mécanique (indice de menu 5.12.1)

### P 5.12.1.1 Mot d’état frein mécanique

Affiche le mot d’état du frein mécanique.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>NA</td><td><strong>Type de paramètre :</strong></td><td>Plage (\* à \*)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>3016</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>WORD</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

### P 5.12.1.2 État du frein mécanique

Indique l’état du contrôleur de frein mécanique.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>NA</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 32767)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>3017</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>INT</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

### P 5.12.1.3 Temps d'ouverture du frein détecté

Indique le temps écoulé entre le relâchement du frein et la détection du changement de charge, lorsque le moteur reprend la charge du frein mécanique.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>NA</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 10000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>3041</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

## 6.6.13.3 Commande de glissement du frein mécanique

La commande de glissement du frein mécanique détecte si l’arbre moteur se déplace lorsque le frein mécanique est appliqué et réagit par une réponse configurable. Cette fonction est utilisée, par exemple, pour contrôler le glissement du frein dans les applications de levage et de pont roulant.

La commande de glissement du frein mécanique peut être utilisée seulement en boucle fermée avec le principe de contrôle FVC+ et la configuration du codeur.

La commande de glissement du frein mécanique est configurée avec les paramètres de réglages du frein 5.12.2.21 Brake Slip Detection Response et 5.12.2.22 Brake Slip Limit.

<span id="page-245"></span>

## 6.6.13.4 Réglages du frein (indice de menu 5.12.2)

### P 5.12.2.1 Sortie de frein

Sélectionner la borne de sortie destinée au contrôle du frein mécanique.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>3007</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/Écriture conditionnelle</td></tr>
</table>
</div>

### P 5.12.2.2 Couple d’amorçage du frein

Configurer le couple à appliquer contre le frein mécanique pendant l'amorçage avant d'ouvrir le frein.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>100</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 200)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>3012</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.12.2.3 Sens d’amorçage du frein

Sélectionner le sens du couple appliqué pendant l'amorçage avant d'ouvrir le frein.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Sens horaire)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>3001</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Clockwise</td><td>Le couple de maintien est appliqué dans le sens horaire avant l’ouverture du frein.</td></tr>
<tr><td>1</td><td>Sens antihoraire</td><td>Le couple de maintien est appliqué dans le sens inverse des aiguilles d’une montre avant d’ouvrir le frein.</td></tr>
<tr><td>2</td><td>Sens de référence</td><td>Le couple de maintien est appliqué dans la même direction que la référence avant l’ouverture du frein.</td></tr>
</table>
</div>

### P 5.12.2.4 Temps d’amorçage du frein

Configurer le temps d'amorçage.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0,2</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 5)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>3000</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.12.2.5 Délai temps amorçage du frein

Configurer le délai à respecter avant de générer un avertissement si l’amorçage ne peut pas être finalisé.

<span id="page-246"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>5</td><td><strong>Type de paramètre :</strong></td><td>Plage (2 à 10)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>3006</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.12.2.6 Temps d’ouverture du frein

Configurer le temps nécessaire du frein mécanique pour l’ouverture et le relâchement de la charge.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0,5</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.1 à 30)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>3003</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.12.2.7 Entrée frein ouvert

Sélectionner la borne d’entrée pour un signal d’indication d’ouverture du frein mécanique.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>3010</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.12.2.8 Temps de maintien

Configurer le temps de maintien. Le temps de maintien correspond à la durée pendant laquelle le variateur maintient la charge avant la fermeture du frein mécanique pour permettre un redémarrage instantané.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 60)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>3013</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.12.2.9 Vit. fermeture frein

Configurer la vitesse d’activation du frein (borne de commande basse).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>5</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 25)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>3002</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.12.2.10 Temporisation de fermeture frein

Configurer le temps nécessaire à la fermeture et au maintien de la charge du frein mécanique.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0,5</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.1 à 30)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>3004</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.12.2.11 Entrée frein fermé

<span id="page-247"></span>

Sélectionner la borne d’entrée pour un signal de fermeture du frein mécanique.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>3011</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.12.2.12 Temps de désengagement du frein

Configurer la durée entre la fermeture du frein et le relâchement du couple de maintien.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0,2</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 5)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>3005</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.12.2.13 Largeur de bande ouverture du frein

Configurer la largeur de bande du contrôle d'ouverture.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>100</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 10000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>3015</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.12.2.15 Fermeture immédiate du frein en cas de défaut

Permet la fermeture immédiate du frein en cas de défaut. Certains défauts provoquent la décélération jusqu’à zéro. Si ce n’est pas le cas, le frein attend que la vitesse soit suffisamment basse.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1 (Activé)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>3040</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>BOOL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

![](../../_img/p0247-13.png){width=362px}

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Désactivé</td><td>Désactive la fonction.</td></tr>
<tr><td>1</td><td>Activée</td><td>Active cette fonction.</td></tr>
</table>
</div>

### P 5.12.2.20 Temps d’erreur de retour état du frein

Configurer le temps de surveillance de l’erreur de retour de freinage. L’erreur est déclenchée si le(s) retour(s) d’ouverture ou de fermeture du frein diffère(nt) du signal de commande pendant le temps défini. La surveillance démarre lorsque la commande d’ouverture ou de fermeture du frein est envoyée ou lorsqu’au moins un signal de retour change d’état.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 30)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>3043</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

![](../../_img/p0247-19.png){width=701px}

<span id="page-248"></span>

### P 5.12.2.21 Réponse de détection de glissement de frein

Sélectionner la réponse à un glissement de frein détecté.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1 (Avertissement)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>3031</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Off</td><td>Cette caractéristique est désactivée.</td></tr>
<tr><td>1</td><td>Avertissement</td><td>Le variateur émet un avertissement.</td></tr>
<tr><td>2</td><td>Mode de rattrapage</td><td>Le mode de rattrapage maintient la charge en place lorsqu’une erreur de glissement du frein est détectée.</td></tr>
</table>
</div>

### P 5.12.2.22 Limite de glissement du frein

Configurer l’angle du glissement de frein maximal autorisé.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>60</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 3600)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>3030</td><td><strong>Unité :</strong></td><td>°</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>
