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

||**Param**|**ètres**||**Param**<br>|**ètres**<br>|
|---|---|---|---|---|---|
||0<br>**Fonction**|**Réglage**||11<br>**Fonction**|**Réglage**|
|FC|9.1<br><br>||FC|11.<br>Paramétre 4-30||
|+24 V|F09<br>12<br>Paramétre 5-11|[1] Réinitiali-|+24 V<br>12|BE2<br>Fonction perte|[1] Avertis-|
|+24 V|30B<br>13<br>E.digit.born.19|sation alarme|13<br>+24 V|130<br>signal de retour|sement|
|D IN<br>|1<br><br>18<br>* = valeur par d|éfaut|D IN<br>18|moteur<br>||
|D IN|19<br>**Remarques/com**|**mentaires :**|D IN<br>19|Paramétre 4-31<br>Erreur vitesse||
||||D IN<br>27||50|
|D IN|27||<br>|signal de retour||
|D IN|29||D IN<br>29|<br>moteur||
|D IN|32||D IN<br>32|Paramétre 4-32||
|D IN|33||D IN<br>33|Fonction tempo.<br>signal de retour<br>moteur|5 s|
|+10 V|50||+10 V<br>50|Paramétre 7-00<br>PID vit.source|[1] Codeur 24<br>V|
|<br>A IN|53||A IN<br>53|ret.||
|<br>|||A IN<br>54|Paramétre 5-70||
|A IN|54|||Pt/t db|1024*|
|COM|55||COM<br> <br>55|sr co.orn.<br>32 33||
|A OUT|42||A OUT<br>42|Paramétre 13-00<br>Mode contr. log<br>|[1] Actif|
|||||avancé||
||||01|Paramétre 13-01<br>|[19] Avertis-|
||||1<br>|Événement de||
||||R<br>02<br>|<br>démarrage|sement|
|**Tableau**<br>|**7.7 Réinitialisation d’alarme externe**<br>||03|Paramétre 13-02<br>Événement<br>d'arrêt|[44] Touche<br>Reset|
|.2.5|hermistance du moteur|||Paramétre 13-10<br>Opérande|[21] N°<br>avertiss|
|**VIS!**||||comparateur|.|
|||||Paramétre 13-11||
|**our sat**|**isfaire aux exigences d'isolation PE**|**LV, utiliser des**||Opérateur|*[1] ≈|
|**hermist**|**ances à isolation renforcée ou dou**|**ble.**||comparateur<br>||
|||||Paramétre 13-12<br>||
|||||Valeur|61|
||**Param**|**ètres**||comparateur||
||1<br>**Fonction**|**Réglage**||Paramétre 13-51<br>||
|FC|10.1<br>Paramétre 1-90|[2] Arrêt||Événement|[22]|
|+24 V|BE2<br>12<br> <br>P|<br>hi||contr. log|Comparateur 0|
|+24 V|30<br>13<br>rotect.<br>|termstance||avancé||
||1<br><br>thermique mot.|||Paramétre 13-52||
|D IN|18<br>||||[32] Déf sort|
|<br>|Paramétre 1-93|[1] Entrée||Action contr.|. .<br>di A bas|
|D IN|19<br>Source|ANA 53||logique avancé|g.|
|D IN|27<br><br>|||Paramétre 5-40|[80] Sortie|
|D IN|29<br>Thermistance|||Fonction relais|digitale A|
|D IN|32<br>Paramétre 6-19|||* = valeurpar d|éfaut|

### 7.2.5 Thermistance du moteur

**AVIS!**

**Pour satisfaire aux exigences d'isolation PELV, utiliser des thermistances à isolation renforcée ou double.**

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
