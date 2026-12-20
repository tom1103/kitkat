# 3 Exemples d'applications

## 3.1 Introduction

### 3.1.1 Raccordement du codeur

Le but de cette consigne est de faciliter le processus de raccordement du codeur au variateur de fréquence. Avant d'installer le codeur, les réglages élémentaires pour un système de contrôle de vitesse en boucle fermée sont affichés.

![](_img/p0051-06.png){width=291px}

![](_img/p0051-07.png){width=307px}

**Illustration 3.2 Codeur incrémental 24 V, longueur de câble maximale 5 m (16,4 pi)**

## 3 3

### 3.1.2 Sens de rotation du codeur

![](_img/p0051-11.png){width=173px}

**Illustration 3.1 Codeur 24 V**

L'ordre d'entrée des impulsions dans le variateur de fréquence détermine le sens du codeur. La direction horaire signifie que le canal A est 90 degrés électriques avant le canal B.

La direction antihoraire signifie que le canal B est 90 degrés électriques avant A.

Le sens est déterminé en examinant l'extrémité de l'arbre.

### 3.1.3 Système de variateur en boucle fermée

Un système de variateur comprend en général différents éléments tels que :

- moteur ;

- frein (multiplicateur, frein mécanique) ;

- variateur de fréquence ;

- codeur comme système de retour ;

- résistance de freinage comme freinage

   - dynamique ;

- transmission ;

- charge.

Les applications exigeant une commande de frein mécanique requièrent normalement une résistance de freinage.

<span id="page-52"></span>

### 3.2.2 Vitesse

![](_img/p0052-04.png){width=76px}

![](_img/p0052-05.png){width=351px}

![](_img/p0052-06.png){width=290px}

![](_img/p0052-07.png){width=290px}

*Illustration 3.3 Configuration élémentaire pour la commande*

**Tableau 3.2 Référence de vitesse analogique (tension)**

![](_img/p0052-09.png){width=313px}

## 3.2 Exemples d'applications

### 3.2.1 AMA

![](_img/p0052-12.png){width=313px}

**Tableau 3.3 Référence de vitesse analogique (courant)**

**Tableau 3.1 AMA avec borne 27 connectée**

<span id="page-53"></span>

![](_img/p0053-04.png){width=313px}

**Tableau 3.4 Référence de vitesse (à l'aide d'un potentiomètre manuel)**

|||**Paramètres**||
|---|---|---|---|
||.10|**Fonction**|**Réglage**|
|FC<br>+24 V<br>+24 V|12<br>13<br>30BF100|Paramétre 5-10<br>E.digit.born.18|*[8] Démarrage|
|D IN<br>|18<br>1|Paramétre 5-12|[19] Gel|
|D IN<br>|19|E.digit.born.27|référence|
|D IN|27|Paramétre 5-13|[21] Accélé-|
|D IN|29|E.digit.born.29|ration|
|D IN|32|Paramétre 5-14|[22] Décélé-|
|D IN|33|E.digit.born.32|ration|
|||* = valeur par défaut||
|||**Remarques/com**|**mentaires :**|
|+10 V|50|||
|A IN|53|||
|A IN|54|||
|COM|55|||
|A OUT|42|||

![](_img/p0053-07.png){width=284px}

**Illustration 3.4 Accélération/décélération**

### 3.2.3 Marche/arrêt

|||**Param**<br>|**ètres**<br>|
|---|---|---|---|
|FC|.10|**Fonction**|**Réglage**|
||98|Pét 510||
|+24 V<br>+24 V|130BF0<br>12<br>13|aramre -<br>E.digit.born.18|[8] Démarrage|
|D IN<br>D IN|19<br>18|Paramétre 5-11|*[10] Inversion|
|D IN|27|E.digit.born.19||
|D IN|29|||
|D IN<br>D IN|32<br>33|Paramétre 5-12<br>E.digit.born.27|[0] Inactif|
|||Paramétre 5-14<br>E.digit.born.32|[16] Réf<br>prédéfinie bit 0|
|+10 V|50|Paramétre 5-15|[17] Réf|
|A IN|53|E.digit.born.33|prédéfinie bit 1|
|A IN|54|Paramétre 3-10||
|COM|55|Réf.prédéfinie||
|A OUT|42|Réf.prédéfinie 0|25%|
|||Réf.prédéfinie 1|50%|
|||Réf.prédéfinie 2<br>Réf.prédéfinie 3|75%<br>100%|
|||* = valeur par défaut||
|||**Remarques/com**|**mentaires :**|

**Tableau 3.6 Démarrage/arrêt avec inversion et 4 vitesses prédéfinies**

**Tableau 3.5 Accélération/décélération**

<span id="page-54"></span>

### 3.2.4 Réinitialisation d'alarme externe

### 3.2.6 SLC

|||||||**Paramètres**|||||||||**Paramètres**|||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|+24 V<br>+24 V<br>D IN|FC|12<br>13<br>18|130BF099.10|Paramétre 5-11<br>E.digit.born.19<br>* = valeur par défaut|**Fonction**||[1] Reset|**Réglage**|+24 V<br>+24 V<br>D IN|FC|12<br>13<br>18|130BE211.11|Paramétre 4-30<br>Fonction perte<br>signal de retour<br>moteur|**Fonction**||[1] Avertis-<br>sement|**Réglage**|
|D IN<br>D IN||19<br>27||**Remarques/commentaires :**|||||D IN<br>D IN||19<br>27||Paramétre 4-31<br>Erreur vitesse<br>signal de retour|||50||
|D IN||29|||||||D IN||29||moteur|||||
|D IN||32|||||||D IN||32||Paramétre 4-32|||||
|D IN||33|||||||D IN||33||Fonction tempo.<br>signal de retour<br>moteur|||5 s||
|+10 V||50|||||||+10 V<br>A IN||50<br>53||Paramétre 7-00<br>PID vit.source<br>ret.|||[1] Codeur 24<br>V||
|A IN||53|||||||A IN||54||Paramétre 5-70|||||
|A IN||54|||||||COM||55||Pts/tr cod.born.|||1024*||
|COM||55|||||||||||32 33|||||
|A OUT||42|||||||A OUT<br>R1||42<br>01<br>02<br>03||Paramétre 13-00<br>Mode contr. log<br>avancé<br>Paramétre 13-01<br>Événement de<br>démarrage|||[1] Actif<br>[19] Avertis-<br>sement||
|**Tableau 3.7 Réinitialisation d'alarme externe**|||||||||||||Paramétre 13-02<br>Événement<br>d'arrêt|||[44] Touche<br>Reset||

### 3.2.5 Thermistance moteur

||||||||||||||Paramétre 13-10<br>Opérande<br>comparateur|||[21] N° avertiss.||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

**AVIS!**

||||||||||||||Paramétre 13-11|||||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

**Pour satisfaire aux exigences d'isolation PELV, utiliser des thermistances à isolation renforcée ou double.**

|||||||**Paramètres**|||||||Opérateur<br>comparateur<br>Paramétre 13-12<br>Valeur<br>comparateur|||*[1] ≈<br>61||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|+24 V<br>+24 V<br>D IN<br>D IN|FC|12<br>13<br>18<br>19|130BE210.11|Paramétre 1-90<br>Protect.<br>thermique mot.<br>Paramétre 1-93<br>Source|**Fonction**||[2] Arrêt<br>thermistance<br>[1] Entrée ANA<br>53|**Réglage**|||||Paramétre 13-51<br>Événement<br>contr. log<br>avancé<br>Paramétre 13-52<br>Action contr.<br>logique avancé|||[22]<br>Comparateur 0<br>[32] Déf. sort.<br>dig. A bas||

![](_img/p0054-09.png){width=313px}

**Tableau 3.8 Thermistance moteur**

<span id="page-55"></span>

|**Paramètres**|
|---|
|**Fonction**<br>**Réglage**|
|Paramétre 5-40<br>Fonction relais<br>[80] Sortie<br>digitale A|
|* = valeurpar défaut|
|**Remarques/commentaires :**|
|Si la limite dans la surveillance<br>|
|du signal de retour est|
|dépassée, l'avertissement 61|
|Surveillance du signal de retour<br>apparaît. Le SLC surveille|
|l'avertissement 61 Surveillance du<br>|
|signal de retour.Si l'avertis-|
|sement 61, Surveillance du signal|
|de retour, devient vrai, le relais<br>1 est déclenché.|
|L'équipement externe peut<br>|
|indiquer qu'il faut procéder à|
|l'entretien. Si l'erreur de signal<br>de retour redescend sous la|
|limite en moins de 5 s, le|
|variateur de fréquence continue<br>à fonctionner et l'avertissement<br>disparaît. Le relais 1 reste|
|enclenché tant que la touche|
|[Off/Reset] n'estpas actionnée.|

**Tableau 3.9 Utilisation du SLC pour régler un relais**

<span id="page-56"></span>
