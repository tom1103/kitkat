# 6 Exemples de configuration d'applications

Les exemples de cette partie servent de référence rapide pour les applications courantes.

- Les réglages des paramètres correspondent aux valeurs régionales par défaut sauf indication contraire (sélection au paramétre 0-03 Regional Settings).

- Les paramètres associés aux bornes et leurs réglages sont indiqués à côté des dessins.

- Le réglage des commutateurs des bornes analogiques A53 ou A54 est aussi représenté.

**AVIS!**

**En cas d'utilisation de la fonctionnalité STO en option, un cavalier peut être nécessaire entre la borne 12 (ou 13) et la borne 37 pour que le variateur de fréquence fonctionne avec les valeurs de programmation par défaut.**

![](_img/p0039-10.png){width=649px}

*Tableau 6.2 Transducteur de retour de tension analogique*

**Tableau 6.1 Transducteur de retour de courant analogique**

<span id="page-40"></span>

![](_img/p0040-03.png){width=649px}

**Tableau 6.3 Transducteur de retour de tension analogique (4 fils)**

### 6.1.2 Vitesse

![](_img/p0040-06.png){width=313px}

**Tableau 6.5 Référence de vitesse analogique (courant)**

![](_img/p0040-08.png){width=313px}

**Tableau 6.6 Référence de vitesse (à l'aide d'un potentiomètre manuel)**

**Tableau 6.4 Référence de vitesse analogique (tension)**

<span id="page-41"></span>

### 6.1.3 Marche/arrêt

![](_img/p0041-04.png){width=313px}

**Tableau 6.7 Ordre de marche/arrêt avec verrouillage externe**

||||**Param**|**ètres**<br>|
|---|---|---|---|---|
|FC||.10|**Fonction**|**Réglage**|
|+24 V<br>+24 V<br>D IN|12<br>13<br>18|130BB681|Paramétre 5-10<br>Terminal 18<br>Digital Input|[8]<br>Démarrage*|
|D IN|19||Paramétre 5-12|[7] Verrouillage|
|COM|20||Terminal 27|ext.|
|D IN|27||Digital Input||
|D IN<br>|29<br>||* = valeur par d|éfaut|
|D IN<br>D IN<br>D IN<br>+10 V<br>A IN<br>A IN|32<br>33<br>37<br>50<br>53<br>54||**Remarques/com**<br>Si leparamétre 5<br>Digital Inputest<br>Inactif, aucun ca<br>requis sur la bor<br>D IN 37 est une|**mentaires :**<br>-12 Terminal 27<br>réglé sur[0]<br>valier n'est<br>ne 27.<br>option.|
|COM<br>A OUT|55<br>42||||
|COM<br>R1<br>R2|39<br>01<br>02<br>03<br>04<br>05<br>06||||

**Tableau 6.8 Ordre de marche/arrêt sans verrouillage externe**

![](_img/p0041-08.png){width=313px}

**Tableau 6.9 Autorisation de marche**

### 6.1.4 Réinitialisation d'alarme externe

|||**Param**<br>|**ètres**<br>|
|---|---|---|---|
|FC|.10|**Fonction**|**Réglage**|
|+24 V<br>+24 V<br>D IN|12<br>13<br>18<br>130BB682|Paramétre 5-11<br>Terminal 19<br>Digital Input|[1] Reset|
|D IN|19|* = valeur par d|éfaut|
|COM|20|**Remarques/com**|**mentaires :**|
|D IN|27|D IN 37 est une|option.|
|D IN|29|||
|D IN|32|||
|D IN|33|||
|D IN|37|||
|+10 V|50|||
|A IN|53|||
|A IN|54|||
|COM|55|||
|A OUT|42|||
|COM|39|||

**Tableau 6.10 Réinitialisation d'alarme externe**

<span id="page-42"></span>

### 6.1.5 RS485

![](_img/p0042-04.png){width=313px}

**Tableau 6.11 Raccordement du réseau RS485**

### 6.1.6 Thermistance moteur

**ATTENTION**

#### ISOLATION THERMISTANCE

**Risque de blessures ou de dommages à l'équipement.**

- **Utiliser uniquement des thermistances comportant une isolation renforcée ou double pour satisfaire aux exigences d'isolation PELV.**

|||**Param**<br>|**ètres**<br>|
|---|---|---|---|
|||**Fonction**|**Réglage**|
|VLT<br>+24 V<br>+24 V<br>D IN|12<br>13<br>18|Paramétre 1-90<br>Motor Thermal<br>Protection|[2] Arrêt<br>thermistance|
|D IN|19|Paramétre 1-93 T|[1] Entrée|
|COM|20|hermistor Source|ANA 53|
|D IN|27|* = valeur par dé|faut|
|D IN|29|||
|D IN|32|**Remarques/com**|**mentaires :**|
|D IN|33|Si seul un avertis|sement est|
|+10 V<br>A IN<br>D IN|50<br>53<br>37|souhaité, le<br>paramétre 1-90 M<br>Protectiondoit êt<br>Ati Thit|otor Thermal<br>re réglé sur[1]|
|A IN<br>COM|54<br>55|vers. erms.<br>D IN 37 est une o|ption.|
|A OUT|42|||
|COM|39|||
|A53<br>U - I|130BB686.12|||

**Tableau 6.12 Thermistance moteur**

<span id="page-43"></span>
