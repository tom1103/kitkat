# 7 Exemples d'applications

## 7.1 Introduction

Les exemples de cette partie servent de référence rapide pour les applications courantes.

- Les réglages des paramètres correspondent aux valeurs régionales par défaut sauf indication contraire (sélection au paramétre 0-03 Réglages régionaux).

- Les paramètres associés aux bornes et leurs réglages sont indiqués à côté des dessins.

- Le réglage des commutateurs des bornes analogiques 53 ou 54 est aussi représenté.

**AVIS!**

**Lorsque la fonction STO n'est pas utilisée, un cavalier est nécessaire entre les bornes 12, 37 et 38 pour que le variateur de fréquence fonctionne avec les valeurs de programmation d'usine par défaut.**

## 7.2 Exemples d'applications

### 7.2.1 AMA

![](_img/p0051-13.png){width=313px}

**Tableau 7.1 AMA avec borne 27 connectée**

### 7.2.2 Vitesse

![](_img/p0051-16.png){width=313px}

**Tableau 7.2 Référence de vitesse analogique (tension)**

![](_img/p0051-18.png){width=313px}

**Tableau 7.3 Référence de vitesse analogique (courant)**

<span id="page-52"></span>

![](_img/p0052-03.png){width=313px}

**Tableau 7.4 Référence de vitesse (à l’aide d’un potentiomètre manuel)**

![](_img/p0052-05.png){width=313px}

![](_img/p0052-06.png){width=303px}

**Illustration 7.1 Accélération/décélération**

### 7.2.3 Marche/arrêt

![](_img/p0052-09.png){width=313px}

**Tableau 7.6 Démarrage/arrêt avec inversion et 4 vitesses prédéfinies**

**Tableau 7.5 Accélération/décélération**

<span id="page-53"></span>

### 7.2.4 Réinitialisation d’alarme externe

### 7.2.6 SLC

|||||||**Paramètres**|||||||||**Paramètres**|||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|+24 V<br>+24 V<br>D IN|FC|12<br>13<br>18|130BF099.10|Paramétre 5-11<br>E.digit.born.19<br>* = valeur par défaut|**Fonction**||[1] Réinitiali-<br>sation alarme|**Réglage**|+24 V<br>+24 V<br>D IN|FC|12<br>13<br>18|130BE211.11|Paramétre 4-30<br>Fonction perte<br>signal de retour<br>moteur|**Fonction**||[1] Avertis-<br>sement|**Réglage**|
|D IN<br>D IN||19<br>27||**Remarques/commentaires :**|||||D IN<br>D IN||19<br>27||Paramétre 4-31<br>Erreur vitesse<br>signal de retour|||50||
|D IN||29|||||||D IN||29||moteur|||||
|D IN||32|||||||D IN||32||Paramétre 4-32|||||
|D IN||33|||||||D IN||33||Fonction tempo.<br>signal de retour<br>moteur|||5 s||
|+10 V||50|||||||+10 V<br>A IN||50<br>53||Paramétre 7-00<br>PID vit.source<br>ret.|||[1] Codeur 24<br>V||
|A IN||53|||||||A IN||54||Paramétre 5-70|||||
|A IN||54|||||||COM||55||Pts/tr cod.born.|||1024*||
|COM||55|||||||||||32 33|||||
|A OUT||42|||||||A OUT<br>R1||42<br>01<br>02<br>03||Paramétre 13-00<br>Mode contr. log<br>avancé<br>Paramétre 13-01<br>Événement de<br>démarrage|||[1] Actif<br>[19] Avertis-<br>sement||
|**Tableau 7.7 Réinitialisation d’alarme externe**|||||||||||||Paramétre 13-02<br>Événement<br>d'arrêt|||[44] Touche<br>Reset||

### 7.2.5 Thermistance du moteur

||||||||||||||Paramétre 13-10<br>Opérande<br>comparateur|||[21] N°<br>avertiss.||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

**AVIS!**

||||||||||||||Paramétre 13-11|||||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

**Pour satisfaire aux exigences d'isolation PELV, utiliser des thermistances à isolation renforcée ou double.**

|||||||**Paramètres**|||||||Opérateur<br>comparateur<br>Paramétre 13-12<br>Valeur<br>comparateur|||*[1] ≈<br>61||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|+24 V<br>+24 V<br>D IN<br>D IN<br>D IN<br>D IN|FC|12<br>13<br>18<br>19<br>27<br>29|130BE210.11|Paramétre 1-90<br>Protect.<br>thermique mot.<br>Paramétre 1-93<br>Source<br>Thermistance|**Fonction**||[2] Arrêt<br>thermistance<br>[1] Entrée<br>ANA 53|**Réglage**|||||Paramétre 13-51<br>Événement<br>contr. log<br>avancé<br>Paramétre 13-52<br>Action contr.<br>logique avancé<br>Paramétre 5-40<br>Fonction relais|||[22]<br>Comparateur 0<br>[32] Déf. sort.<br>dig. A bas<br>[80] Sortie<br>digitale A||
|D IN||32||Paramétre 6-19|||||||||* = valeur par défaut|||||

![](_img/p0053-09.png){width=313px}

**Tableau 7.8 Thermistance du moteur**

<span id="page-54"></span>

|**Paramètres**|
|---|
|**Remarques/commentaires :**|
|Si la limite dans la surveillance|
|du signal de retour est<br>|
|dépassée, l'avertissement 61,|
|Feedback monitor (Surveillance|
|retour)apparaît. Le SLC surveille|
|l'avertissement 61, Feedback|
|monitor(Surveillance retour).Si|
|l'avertissement 61, Feedback<br>monitor(Surveillance retour),|
|devient vrai, le relais 1 est<br>déclenché.|
|L'équipement externe peut|
|indiquer qu'il faut procéder à|
|l'entretien. Si l'erreur de signal<br>de retour redescend sous la|
|limite en moins de 5 s, le|
|variateur de fréquence continue|
|à fonctionner et l'avertissement|
|disparaît. Le relais 1 reste|
|enclenché tant que la touche|
|[Off/Reset] n'estpas actionnée.|

**Tableau 7.9 Utilisation du SLC pour régler un relais**

<span id="page-55"></span>
