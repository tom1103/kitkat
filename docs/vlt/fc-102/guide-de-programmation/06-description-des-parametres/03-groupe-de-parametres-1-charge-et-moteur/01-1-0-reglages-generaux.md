# 6.3.1 1-0* Réglages généraux

Définir si le variateur fonctionne en boucle ouverte ou en boucle fermée.

### 1-00 Mode Config.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>–</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Ce paramètre ne peut pas être modifié lorsque le moteur est en marche.

**REMARQUE**

Lorsque ce paramètre est réglé sur [3] Boucle fermée, les ordres Inversion et Démarrage avec inversion n’inversent pas le sens du moteur.

Sélectionner le principe de fonctionnement d’application à utiliser quand une référence distante est active (c.-à-d. via une entrée analogique ou bus de terrain). Une référence distante peut uniquement être active lorsque le paramètre 3-13 Type référence est réglé sur [0] Mode Hand/Auto ou [1] A distance.

<span id="page-81"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Boucle ouverte</td><td>La vitesse du moteur est déterminée par l’application d’une référence de vitesse ou par le réglage de la vitesse en mode Hand on. La boucle ouverte est également utilisée si le variateur fait partie d’un système de boucle fermée basé sur un contrôleur du PID externe fournissant un signal de référence de vitesse comme sortie.</td></tr>
<tr><td>[3]</td><td>Boucle fermée</td><td>La vitesse du moteur est déterminée par une référence provenant du contrôleur du PID intégré qui change la vitesse du moteur dans le cadre d’un processus de contrôle en boucle fermée<br>(une pression ou un débit constant, par exemple). Configurer le contrôleur du PID dans le groupe de paramètres 20-** Retour ou via la configuration des fonctions accessible en appuyant sur [Quick Menu].</td></tr>
</table>
</div>

### 1-01 Principe Contrôle Moteur

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[1] VVC+</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Sélectionner le principe de contrôle du moteur à employer.

REMARQUE : Le flux sans capteur n’est pas disponible car il doit être activé par défaut via un code de licence ou commandé en usine.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>U/f</td><td></td></tr>
<tr><td>[1]*</td><td>VVC+</td><td>Le principe de contrôle vectoriel de tension convient à la plupart des applications. L’avantage principal du mode VVC+ est le recours à un modèle de moteur robuste.</td></tr>
<tr><td>[2]</td><td>Flux sans capteur</td><td>Contrôle vectoriel du flux sans retour du codeur, pour une installation simple et une robustesse face aux changements soudains de charge.</td></tr>
</table>
</div>

### 1-03 Caract. couple

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>–</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Sélectionner la caractéristique de couple nécessaire. VT et AEO permettant de faire des économies d’énergie.

<span id="page-82"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Couple compresseur</td><td>Pour la commande de vitesse des compresseurs à vis et à spirale. Fournit une tension optimisée pour une caractéristique de charge de couple constant du moteur dans toute la plage s’étendant jusqu’à 10 Hz.</td></tr>
<tr><td>[1]</td><td>Couple variable</td><td>Pour la commande de vitesse des pompes centrifuges et<br>des ventilateurs. À utiliser également en cas de commande<br>de plusieurs moteurs sur le même variateur (p. ex. multiples ventilateurs de condenseur ou de tour de refroidissement). Fournit une tension optimisée pour une caractéristique de charge au carré du moteur.</td></tr>
<tr><td>[2]</td><td>Optim.AUTO énergie CT</td><td>Pour une commande de vitesse avec efficacité énergétique optimale des compresseurs à vis et à spirale. Fournit une tension optimisée pour une caractéristique de charge de couple constant du moteur dans toute la plage s’étendant jusqu’à 15 Hz. La caractéristique d’optimisation automatique de l’énergie (AEO) adapte aussi la tension à la situation exacte de la charge de courant, réduisant ainsi la consommation et le bruit du moteur. Pour atteindre des performances optimales, définir correctement le facteur de puissance du moteur cos phi. Cette valeur est définie au paramètre 14-43 Cos phi moteur. La valeur par défaut de ce paramètre est automatiquement ajustée lorsque les données du moteur sont programmées. Ces réglages garantissent une tension optimale du moteur. Si le facteur de puissance du moteur cos phi nécessite un ajustement, une fonction AMA peut être exécutée<br>à l’aide du paramètre 1-29 Adaptation auto. au moteur (AMA).<br>Il est rarement nécessaire d’adapter le paramètre de facteur de puissance du moteur manuellement.</td></tr>
<tr><td>[3]</td><td>Optim.AUTO énergie VT</td><td>Permet d’assurer une commande de vitesse écoénergétique optimale des pompes centrifuges et des ventilateurs. Fournit une tension optimisée pour une caractéristique de charge de couple au carré du moteur. La caractéristique d’optimisation automatique de l’énergie (AEO) adapte aussi la tension à la situation exacte<br>de la charge de courant, réduisant ainsi la consommation et le bruit du moteur. Pour atteindre des performances optimales, définir correctement le facteur de puissance du moteur cos phi. Cette valeur est définie au paramètre 14-43 Cos phi moteur. Ce paramètre a une valeur par défaut et il est automatiquement ajusté au moment de la programmation des données du moteur. Ces réglages garantissent une tension optimale du moteur. Si le facteur de puissance du moteur cos phi nécessite un ajustement, une fonction AMA peut être exécutée à l’aide du paramètre 1-29 Adaptation auto. au moteur (AMA). Il est rarement nécessaire d’adapter le paramètre de facteur de puissance du moteur manuellement.</td></tr>
</table>
</div>

1-05 Configuration mode Local

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Boucle ouverte</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
</table>
</div>

![](../../_img/p0082-04.png){width=701px}

<span id="page-83"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner le mode de configuration de l’application (paramètre 1-00 Mode Config.), à savoir le principe de contrôle de l’application, à utiliser quand une référence locale (LCP) est active. Une référence locale peut uniquement être active lorsque le paramètre 3-13 Type référence est réglé sur [0] Mode Hand/Auto ou [2] Local . Par défaut, la référence locale est uniquement active en mode Hand on.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Boucle ouverte</td><td></td></tr>
<tr><td>[2]</td><td>= mode par. 1-00</td><td></td></tr>
</table>
</div>

### 1-06 Sens horaire

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Normal</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

**REMARQUE**

Ce paramètre ne peut pas être réglé lorsque le moteur est en marche.

Ce paramètre définit le terme sens horaire correspondant à la flèche de direction du LCP. Permet de changer facilement le sens de rotation de l’arbre sans intervertir les fils du moteur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Normal</td><td>L’arbre moteur tourne dans le sens horaire lorsque le variateur est raccordé au moteur comme suit : U⇒U, V⇒V et W⇒W.</td></tr>
<tr><td>[1]</td><td>Inverse</td><td>L’arbre moteur tourne dans le sens antihoraire lorsque le variateur est raccordé au moteur comme suit : U⇒U, V⇒V et W⇒W.</td></tr>
<tr><td>[2]</td><td>Inverse all</td><td>Inverse le sens du moteur, le sens du signal de retour et le décalage de l’angle sur le moteur PM.</td></tr>
</table>
</div>
