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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th colspan="2"><strong>Paramètres</strong></th></tr>
<tr><td rowspan="5">FC 130BB681.10 +24 V 12<br>+24 V 13<br>D IN 18<br>D IN 19<br>COM 20<br>D IN 27<br>D IN 29<br>D IN 32<br>D IN 33<br>D IN 37<br>+10 V 50<br>A IN 53<br>A IN 54<br>COM 55<br>A OUT 42<br>COM 39<br>01<br>R1 02<br>03<br>04<br>R2 05<br>06</td><td><strong>Fonction</strong></td><td><strong>Réglage</strong></td></tr>
<tr><td>Paramétre 5-10 Terminal 18 Digital Input</td><td>[8] Démarrage*</td></tr>
<tr><td>Paramétre 5-12 Terminal 27 Digital Input</td><td>[7] Verrouillage ext.</td></tr>
<tr><td colspan="2">* = valeur par défaut</td></tr>
<tr><td colspan="2"><strong>Remarques/commentaires :</strong><br>Si le paramétre 5-12 Terminal 27 Digital Input est réglé sur [0] Inactif, aucun cavalier n'est requis sur la borne 27.<br>D IN 37 est une option.</td></tr>
</table>
</div>

**Tableau 6.8 Ordre de marche/arrêt sans verrouillage externe**

![](_img/p0041-08.png){width=313px}

**Tableau 6.9 Autorisation de marche**

### 6.1.4 Réinitialisation d'alarme externe

|||**Param**<br>|**ètres**<br>|
|---|---|---|---|
|FC|.10|**Fonction**|**Réglage**|
|+24 V<br>+24 V<br>D IN|12<br>13<br>18<br>130BB682|Paramétre 5-11<br>Terminal 19<br>Digital Input|[1] Reset|
|D IN|19|* = valeur par défaut||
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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th colspan="2"><strong>Paramètres</strong></th></tr>
<tr><td rowspan="5">VLT<br>+24 V 12<br>+24 V 13<br>D IN 18<br>D IN 19<br>COM 20<br>D IN 27<br>D IN 29<br>D IN 32<br>D IN 33<br>D IN 37<br>+10 V 50<br>A IN 53<br>A IN 54<br>COM 55<br>A OUT 42<br>COM 39<br>AU5 3- I 130BB686.12</td><td><strong>Fonction</strong></td><td><strong>Réglage</strong></td></tr>
<tr><td>Paramétre 1-90 Motor Thermal Protection</td><td>[2] Arrêt thermistance</td></tr>
<tr><td>Paramétre 1-93 T hermistor Source</td><td>[1] Entrée ANA 53</td></tr>
<tr><td colspan="2">* = valeur par défaut</td></tr>
<tr><td colspan="2"><strong>Remarques/commentaires :</strong><br>Si seul un avertissement est souhaité, le<br>paramétre 1-90 Motor Thermal Protection doit être réglé sur [1] Avertis. Thermist.<br>D IN 37 est une option.</td></tr>
</table>
</div>

**Tableau 6.12 Thermistance moteur**

<span id="page-43"></span>
