# 10 Exemples d'applications

## 10.1 Applications couramment utilisées

Les exemples de cette partie servent de référence rapide pour les applications courantes.

- Les réglages des paramètres correspondent aux valeurs régionales par défaut sauf indication contraire (sélection au par. 0-03 Réglages régionaux).

- Les paramètres associés aux bornes et leurs réglages sont indiqués à côté des dessins.

- Lorsque le réglage des commutateurs des bornes analogiques A53 ou A54 est nécessaire, ceux-ci sont aussi représentés.

**ATTENTION**

**Les thermistances doivent présenter une isolation renforcée ou double pour satisfaire aux exigences d'isolation PELV.**

![](_img/p0147-11.png){width=311px}

**Tableau 10.1  AMA avec borne 27 connectée**

![](_img/p0147-13.png){width=313px}

**Tableau 10.2 AMA sans borne 27 connectée**

![](_img/p0147-15.png){width=313px}

**Tableau 10.3 Référence de vitesse analogique (tension)**

<span id="page-148"></span>

##### Exemples d'applications

##### Manuel de configuration

![](_img/p0148-03.png){width=649px}

*Tableau 10.4 Référence de vitesse analogique (courant)*

**Tableau 10.5 Ordre de démarrage/arrêt avec Absence sûre du couple**

![](_img/p0148-05.png){width=226px}

*Illustration 10.2 Démarrage par impulsion/arrêt*

<span id="page-149"></span>

##### Exemples d'applications

##### Manuel de configuration

![](_img/p0149-03.png){width=649px}

*Tableau 10.9 Référence de vitesse (à l'aide d'un potentiomètre*

**Tableau 10.7 Démarrage/arrêt avec inversion et 4 vitesses prédéfinies**

![](_img/p0149-05.png){width=311px}

**Tableau 10.8 Réinitialisation d'alarme externe**

![](_img/p0149-07.png){width=313px}

**Tableau 10.10 Accélération/décélération**

<span id="page-150"></span>

![](_img/p0150-03.png){width=649px}

*Illustration 10.3 Accélération/décélération*

**Tableau 10.11 Raccordement du réseau RS-485**

<span id="page-151"></span>

#### Manuel de configuration

![](_img/p0151-03.png){width=649px}

**Tableau 10.13 Utilisation du SLC pour régler un relais**

<span id="page-152"></span>

### 10.1.1 Système de variateur en boucle fermée

**Un système de variateur de fréquence comprend en général différents éléments tels que :**

- Moteur

- Boîte de vitesses

- Frein mécanique

- Variateur de fréquence

- Codeur comme système de retour

- Résistance de freinage pour un freinage dynamique

### 10.1.2 Programmation de la limite de couple et d'arrêt

Dans les applications avec un frein électromécanique externe, comme les applications de levage, il est possible d'arrêter le variateur de fréquence via un ordre d'arrêt standard et d'activer simultanément le frein électromécanique externe.

L'exemple de raccordement montre comment programmer le variateur de fréquence.

Le frein externe peut être relié au relais 1 ou 2.

Programmer la borne 27 sur [2] Lâchage ou [3] Roue libre NF et la borne 29 sur [1] Mode born. 29, Sortie et [27] Limite couple & arrêt.

- Transmission

- Charge

Les applications exigeant une commande de frein mécanique requièrent normalement une résistance de freinage.

![](_img/p0152-19.png){width=307px}

#### Description

Lorsqu'un ordre d'arrêt est actif via la borne 18 et que le variateur de fréquence n'est pas en limite de couple, le moteur suit la rampe de décélération jusqu'à 0 Hz. Si le variateur de fréquence est en limite de couple et qu'un ordre d'arrêt est activé, la borne 29 Sortie (programmée sur [27] Limite couple & arrêt) est activée. Le signal envoyé à la borne 27 passe de '1 logique' à '0 logique' et le moteur commence à passer en roue libre, garantissant ainsi que l'opération de levage s'arrête, même si le variateur lui-même ne peut pas gérer le couple requis (à cause d'une surcharge excessive).

- Démarrage/arrêt avec la borne 18 5-10 E.digit.born.18, [8] Démarrage

- Arrêt rapide avec la borne 27 5-12 E.digit.born.27, [2] Arrêt en roue libre (Contact NF)

- Borne 29 Sortie 5-02 Mode born.29 Borne 29 Mode sortie [1] 5-31 S.digit.born.29Limite de couple et arrêt [27]

- Sortie de relais (Relais 1) 5-40 Fonction relais, [32] Commande de frein mécanique

**Illustration 10.5 Exemple de FC 302 Régulateur PID en boucle fermée**

<span id="page-153"></span>

![](_img/p0153-03.png){width=306px}

**Illustration 10.6 Frein électromécanique externe**

### 10.1.3 Programmation de la commande de vitesse

La vitesse requise du moteur est réglée via un potentiomètre raccordé à la borne 53. La plage de vitesse est comprise entre 0 et 1 500 tr/min correspondant à 0-10 V sur le potentiomètre. Le démarrage et l'arrêt sont commandés par un commutateur raccordé à la borne 18. Le régulateur PID de vitesse surveille le régime effectif du moteur à l'aide d'un codeur incrémental 24 V (HTL) comme signal de retour. Le capteur du signal de retour est un codeur (1 024 impulsions par tour) raccordé aux bornes 32 et 33.

![](_img/p0153-07.png){width=302px}

**Illustration 10.7 Exemple - Connexions de la commande de**

**vitesse**

<span id="page-154"></span>

#### Exemple d'application

||||**Paramè**<br>|**tres**<br>|
|---|---|---|---|---|
|FC||9.10|**Fonction**|**Réglage**|
|+24 V<br>+24 V|12<br>13|30BB83|7-00 PID<br>vit.source ret.|[2] MCB 102|
|D IN|18|1|17-11 Résolution|1024*|
|D IN|19||(PPR)||
|COM|20||13-00 Mode|[1] Actif|
|D IN<br>D IN|27<br>29||contr. log<br>avancé||
|D IN<br>D IN<br>D IN|32<br>33<br>37||13-01 Événemen<br>t de démarrage|[19] Avertis-<br>sement|
||||13-02 Événemen|[44] Touche|
|+10 V|50||t d'arrêt|Reset|
|A IN|53||13-10 Opérande|[21] N°|
|A IN|54||comparateur|avertiss.|
|COM|55||13-11 Opérateur|[1] ≈*|
|A OUT|42||comparateur||
|COM|39<br>||13-12 Valeur<br>comparateur|90|
|1|01<br>02||13-51 Événemen|[22]|
|R|03||t contr. log<br>avancé|Comparateur<br>0|
||04||13-52 Action|[32] Déf. sort.|
|R2|05<br>06||contr. logique<br>avancé|dig. A bas|
||||5-40 Fonction<br>relais|[80] Sortie<br>digitale A|
||||* = valeurpar défaut||
||||**Remarques/comm**<br>L'avertissement 9<br>lorsque le signal d<br>l'encodeur ne cor<br>la référence. Le SL<br>l'avertissement 90<br>sement 90 devien<br>le relais 1 est déc<br>L'équipement ext<br>alors indiquer qu'i<br>procéder à l'entre|**entaires :**<br>0 est émis<br>e retour de<br>respond pas à<br>C surveille<br>et si l'avertis-<br>t TRUE (VRAI),<br>lenché.<br>erne peut<br>l faut<br>tien.|

**Tableau 10.15 Utilisation du SLC pour régler un relais**

<span id="page-155"></span>
