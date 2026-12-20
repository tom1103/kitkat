# 12 Exemples d'applications

Les exemples de cette partie servent de référence rapide pour les applications courantes.

- Les réglages des paramètres correspondent aux valeurs régionales par défaut sauf indication contraire (sélection au paramétre 0-03 Regional Settings).

- Les paramètres associés aux bornes et leurs réglages sont indiqués à côté des dessins.

- Le réglage des commutateurs des bornes analogiques A53 ou A54 est indiqué lorsque c'est nécessaire.

- Pour STO, un cavalier peut être nécessaire entre la borne 12 et la borne 37 lorsque les valeurs de programmation d'usine par défaut sont utilisées.

## 12.1 Programmation d'un système de variateur en boucle fermée

Un système de variateur en boucle fermée comprend les éléments suivants :

- Moteur

![](_img/p0207-12.png){width=284px}

![](_img/p0207-13.png){width=8px}

**Illustration 12.1 Configuration élémentaire pour la commande de vitesse en boucle fermée de FC 302**

- Variateur

- Codeur comme système de retour

- Frein mécanique

- Résistance de freinage pour un freinage dynamique

- Transmission

- Réducteur

- Charge

Les applications exigeant une commande de frein mécanique nécessitent normalement une résistance de freinage.

## 12.2 Configurations de câblage pour l'adaptation automatique au moteur (AMA)

![](_img/p0207-24.png){width=313px}

**Tableau 12.1 Configuration de câblage pour l'AMA avec borne 27 connectée**

<span id="page-208"></span>

#### Exemples d'applications

![](_img/p0208-03.png){width=313px}

**Tableau 12.2 Configuration de câblage pour l'AMA sans borne 27 connectée**

## 12.3 Configurations de câblage pour la référence de vitesse analogique

![](_img/p0208-06.png){width=313px}

**Tableau 12.3 Configuration de câblage pour la référence de vitesse analogique (Tension)**

![](_img/p0208-08.png){width=313px}

**Tableau 12.4 Configuration de câblage pour la référence de vitesse analogique (Courant)**

## 12.4 Configurations de câblage pour marche/arrêt

![](_img/p0208-11.png){width=313px}

**Tableau 12.5 Configurations de câblage pour ordre de marche/arrêt avec Safe Torque Off**

<span id="page-209"></span>

![](_img/p0209-02.png){width=649px}

*Illustration 12.2 Démarrage/Arrêt avec Safe Torque Off D IN 29*

**12 12**

**Tableau 12.6 Configurations de câblage pour impulsion de démarrage/arrêt**

![](_img/p0209-05.png){width=301px}

**Illustration 12.3 Démarrage par impulsion/arrêt**

<span id="page-210"></span>

## 12.5 Configurations de câblage pour une réinitialisation d'alarme externe

![](_img/p0210-04.png){width=313px}

**Tableau 12.8 Configurations de câblage pour une réinitialisation d'alarme externe**

## 12.6 Configuration de câblage pour la référence de vitesse à l'aide d'un potentiomètre manuel

![](_img/p0210-07.png){width=313px}

**Tableau 12.9 Configuration de câblage pour la référence de vitesse (à l’aide d’un potentiomètre manuel)**

## 12.7 Configuration de câblage pour l'accélération/décélération

![](_img/p0210-10.png){width=313px}

**Tableau 12.10 Configuration de câblage pour l’accélération/la décélération**

<span id="page-211"></span>

![](_img/p0211-03.png){width=282px}

**Illustration 12.4 Plus Vite/Moins Vite**

## 12.8 Configuration de câblage pour le raccordement du réseau RS485

![](_img/p0211-06.png){width=313px}

## 12.9 Configuration de câblage pour une thermistance moteur

**AVIS!**

**Les thermistances doivent présenter une isolation renforcée ou double pour satisfaire aux exigences d’isolation PELV.**

![](_img/p0211-10.png){width=313px}

**Tableau 12.12 Configuration de câblage pour une thermistance moteur**

**12 12**

**Tableau 12.11 Configuration de câblage pour le raccordement du réseau RS485**

<span id="page-212"></span>

## 12.10 Configuration de câblage pour une configuration de relais avec contrôleur logique avancé

![](_img/p0212-03.png){width=386px}

|**Param**|**ètres**|
|---|---|
|**Fonction**|**Réglage**|
|Paramétre 5-40|[80] Sortie|
|Fonction relais|digitale A|
|* = valeur par d|éfaut|

**Remarques/commentaires :** Si la limite dans la surveillance du signal de retour est dépassée, l’avertissement 90, Surv. codeur apparaît. Le SLC surveille l’avertissement 90, Surv. codeur et s’il devient VRAI, le relais 1 est déclenché. L’équipement externe peut nécessiter un entretien. Si l’erreur de signal de retour redescend sous la limite en moins de 5 s, le variateur continue à fonctionner et l’avertissement disparaît. Réinitialiser le relais 1 en appuyant sur [Reset] sur le LCP.

**Tableau 12.13 Configuration de câblage pour une configuration de relais avec contrôleur logique avancé**

## 12.11 Configuration de câblage pour commande de frein mécanique

![](_img/p0212-08.png){width=313px}

**Tableau 12.14 Configuration de câblage pour commande de frein mécanique**

<span id="page-213"></span>

![](_img/p0213-03.png){width=306px}

**Illustration 12.5 Commande de frein mécanique**

## 12.12 Configuration de câblage pour le codeur

Le sens de rotation du codeur, identifié en regardant l'extrémité de l'arbre, est déterminé par l'ordre des impulsions entrant dans le variateur. Voir le Illustration 12.6.

- Le sens horaire (CW) signifie que le canal A est 90 degrés électriques avant le canal B.

- Le sens antihoraire (CCW) signifie que le canal B est 90 degrés électriques avant A.

![](_img/p0213-09.png){width=307px}

**Illustration 12.6 Déterminer le sens de rotation du codeur**

**AVIS!**

**Longueur max. de câble 5 m (16 pi).**

![](_img/p0213-13.png){width=305px}

![](_img/p0213-14.png){width=148px}

Codeur 24V ou 10–30V

**Illustration 12.7 Configuration de câblage pour le codeur**

## 12.13 Configuration de câblage pour la limite de couple et d'arrêt

Dans les applications avec un frein électromécanique externe, comme les applications de levage, il est possible d'arrêter le variateur via un ordre d'arrêt standard et d'activer simultanément le frein électromécanique externe. L'Illustration 12.8 montre la programmation de ces connexions du variateur.

Lorsqu'un ordre d'arrêt est actif via la borne 18 et que le variateur n'est pas en limite de couple, le moteur suit la rampe de décélération jusqu'à 0 Hz.

Si le variateur est en limite de couple et qu'un ordre d'arrêt est activé, le système active la sortie de la borne 29 (programmée sur [27] Limite couple & arrêt). Le signal envoyé à la borne 27 passe de 1 logique à 0 logique et le moteur commence à passer en roue libre. Cela garantit que l'opération de levage s'arrête, même si le variateur luimême ne peut pas gérer le couple requis (p. ex. en raison d'une surcharge excessive).

Pour programmer l'arrêt et la limite de couple, raccorder aux bornes suivantes :

- Démarrage/arrêt avec la borne 18

<span id="page-214"></span>

(Paramétre 5-10 E.digit.born.18 [8] Démarrage).

- Arrêt rapide avec la borne 27 (Paramétre 5-12 E.digit.born.27 [2] Arrêt en roue libre (Contact NF)).

- Sortie de borne 29

   - (Paramétre 5-02 Mode born.29 [1] Terminal 29 Mode Output (Mode borne 29 Sortie) et paramétre 5-31 S.digit.born.29 [27] Torque limit & stop (Limite de couple et arrêt)).

- Sortie de relais [0] (Relais 1)

   - (Paramétre 5-40 Fonction relais [32] Ctrl frein mécanique).

![](_img/p0214-09.png){width=291px}

![](_img/p0214-10.png){width=8px}

**Illustration 12.8 Configuration de câblage pour limite de couple et d'arrêt**

<span id="page-215"></span>
