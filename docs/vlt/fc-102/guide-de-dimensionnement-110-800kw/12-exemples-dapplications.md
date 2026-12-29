# 12 Exemples d’applications

Les exemples de cette partie servent de référence rapide pour les applications courantes.

   - Les réglages des paramètres correspondent aux valeurs régionales par défaut sauf indication contraire (sélection au paramétre 0-03 Regional Settings).

   - Les paramètres associés aux bornes et leurs réglages sont indiqués à côté des dessins.

   - Le réglage des commutateurs des bornes analogiques A53 ou A54 est indiqué lorsque c'est nécessaire.

   - Pour STO, un cavalier peut être nécessaire entre la borne 12 et la borne 37 lorsque les valeurs de programmation d'usine par défaut sont utilisées.

- 12.1 Configurations de câblage pour l'adaptation automatique au moteur (AMA)

||||**Param**<br>|**ètres**<br>|
|---|---|---|---|---|
|FC||.10|**Fonction**|**Réglage**|
|+24 V<br>+24 V|12<br>13|30BB929|Paramétre 1-29<br>Automatic|[1] AMA activée<br>compl.|
|D IN|18|1|Motor||
|D IN|19||Adaptation||
|COM|20||(AMA)||
|D IN|27||Paramétre 5-12|[2]* Lâchage|
|D IN|29||Terminal 27||
|D IN|32||Digital Input||
|D IN<br>D IN|33<br>37||* = valeur par défaut||
||||**Remarques/com**|**mentaires :**|
|+10 V|50||régler le groupe|de paramètres|
|A IN|53||1-2* Données m|oteuren|
|A IN|54||fonction de la plaque||
|COM|55||signalétique du|moteur.|
|A OUT|42||||
|COM|39||||

**Tableau 12.1 Configuration de câblage pour l’AMA avec borne 27 connectée**

||||**Param**<br>|**ètres**<br>|
|---|---|---|---|---|
|FC||0.10|**Fonction**|**Réglage**|
|+24 V|12|B93|Paramétre 1-29|[1] AMA activée|
|+24 V|13|130B|Automatic|compl.|
|D IN|18||Motor||
|D IN|19||Adaptation||
|COM|20||(AMA)||
|D IN|27||Paramétre 5-12|[0] Inactif|
|D IN|29||Terminal 27||
|D IN<br>|32<br>||Digital Input||
|D IN<br>D IN|33<br>37||* = valeur par défaut||
||||**Remarques/com**|**mentaires :**|
|+10 V|50||régler le groupe<br>|de paramètres<br>|
|A IN|53||1-2* Données mo|teuren|
|A IN|54||fonction de la plaque||
|COM|55||signalétique du|moteur.|
|A OUT|42||||
|COM|39||||

**Tableau 12.2 Configuration de câblage pour l’AMA sans borne 27 connectée**

## 12.2 Configurations de câblage pour la référence de vitesse analogique

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th colspan="2"><strong>Paramètres</strong></th></tr>
<tr><td rowspan="7">FC e30bb926.11 +10 V 50<br>+<br>A IN 53<br>A IN 54<br>COM 55<br>-<br>A OUT 42<br>0 – 10 V COM 39<br>U - I<br>A53</td><td><strong>Fonction</strong></td><td><strong>Réglage</strong></td></tr>
<tr><td>Paramétre 6-10 Terminal 53 Low Voltage</td><td>0,07 V*</td></tr>
<tr><td>Paramétre 6-11 Terminal 53 High Voltage</td><td>10 V*</td></tr>
<tr><td>Paramétre 6-14 Terminal 53 Low Ref./Feedb. Value</td><td>0 tr/min</td></tr>
<tr><td>Paramétre 6-15 Terminal 53 High Ref./Feedb. Value</td><td>1 500 tr/min</td></tr>
<tr><td colspan="2">* = valeur par défaut</td></tr>
<tr><td colspan="2"><strong>Remarques/commentaires :</strong></td></tr>
</table>
</div>

**12 12**

**Tableau 12.3 Configuration de câblage pour la référence de vitesse analogique (Tension)**

<span id="page-204"></span>

![](_img/p0204-03.png){width=313px}

**Tableau 12.4 Configuration de câblage pour la référence de vitesse analogique (Courant)**

## 12.3 Configurations de câblage pour marche/arrêt

![](_img/p0204-06.png){width=313px}

**Tableau 12.5 Configurations de câblage pour ordre de marche/arrêt avec Safe Torque Off**

![](_img/p0204-08.png){width=308px}

**Illustration 12.1 Démarrage/Arrêt avec Safe Torque Off**

![](_img/p0204-10.png){width=313px}

*Tableau 12.6 Configurations de câblage pour impulsion de*

**Illustration 12.2 Démarrage par impulsion/arrêt**

<span id="page-205"></span>

![](_img/p0205-02.png){width=649px}

**Tableau 12.7 Configurations de câblage pour marche/arrêt avec inversion et 4 vitesses prédéfinies**

**Tableau 12.8 Configurations de câblage pour une réinitialisation d'alarme externe**

**12 12**

<span id="page-206"></span>

## 12.5 Configuration de câblage pour la référence de vitesse à l'aide d'un potentiomètre manuel

![](_img/p0206-04.png){width=313px}

**Tableau 12.9 Configuration de câblage pour la référence de vitesse (à l’aide d’un potentiomètre manuel)**

## 12.6 Configuration de câblage pour l'accélération/la décélération

![](_img/p0206-07.png){width=313px}

**Tableau 12.10 Configuration de câblage pour l’accélération/la décélération**

![](_img/p0206-09.png){width=303px}

**Illustration 12.3 Plus Vite/Moins Vite**

<span id="page-207"></span>

## 12.7 Configuration de câblage pour le raccordement du réseau RS485

![](_img/p0207-04.png){width=313px}

**Tableau 12.11 Configuration de câblage pour le raccordement du réseau RS485**

## 12.8 Configuration de câblage pour une thermistance moteur

**AVIS!**

**Les thermistances doivent présenter une isolation renforcée ou double pour satisfaire aux exigences d’isolation PELV.**

|||**Param**<br>|**ètres**<br>|
|---|---|---|---|
|VLT||**Fonction**|**Réglage**|
|+24 V<br>+24 V<br>D IN|12<br>13<br>18|Paramétre 1-90<br>Motor Thermal<br>Protection|[2] Arrêt<br>thermistance|
|D IN|19|Paramétre 1-93|[1] Entrée ANA|
|COM|20|Thermistor|53|
|D IN|27|Source||
|D IN|29|* = valeur par défaut||
|D IN|32|||
|D IN|33|**Remarques/com**|**mentaires :**|
|D IN|37|Si seul un averti<br>souhaité, régler|ssement est<br>le|
|+10 V<br>A IN|50<br>53|paramétre 1-90<br>Protectionsur[1|Motor Thermal<br>] Avertis|
|A IN<br>COM|54<br>55|<br>Thermist.|.|
|A OUT|42|||
|COM|39|||
|A53<br>U - I|130BB686.12|||

**Tableau 12.12 Configuration de câblage pour une thermistance moteur**

<span id="page-208"></span>

## 12.9 Configuration de câblage pour un contrôleur de cascade

L'Illustration 12.4 montre un exemple avec le contrôleur de cascade de base intégré, une pompe à vitesse variable (principale) et deux pompes à vitesse fixe, un transmetteur 4-20 mA et un verrouillage de sécurité du système.

![](_img/p0208-05.png){width=643px}

![](_img/p0208-06.png){width=55px}

![](_img/p0208-07.png){width=55px}

**Illustration 12.4 Schéma de câblage du contrôleur de cascade**

<span id="page-209"></span>

## 12.10 Configuration de câblage pour une configuration de relais avec contrôleur logique avancé

||**Param**<br><br>|**ètres**<br>|
|---|---|---|
|FC|9.10<br>**Fonction**|**Réglage**|
|+24 V|12<br>B83<br>Paramétre 4-30|[1] Warning|
|+24 V|13<br>30B<br>Motor Feedback|(Avertis-|
|D IN|18<br>1<br>Loss Function|sement)|
|D IN|19<br>Paramétre 4-31|100 RPM|
|COM|20<br>Motor Feedback|(100 tr/min)|
|D IN|27<br>Speed Error||
|D IN<br>|29<br><br>Paramétre 4-32|5 s|
|D IN|32<br>Motor Feedback||
|D IN|33<br>Loss Timeout||
|D IN|||
|<br>+10 V|37<br>50<br>Paramétre 7-00 S<br>peed PID<br>|[2] MCB 102|
|A IN|53<br>Feedback Source||
|A IN|54<br>Paramétre 17-11|1024*|
|COM|55<br>Resolution (PPR)||
|A OUT|42<br>Paramétre 13-00|[1] On (Actif)|
|COM|39<br>SL Controller<br>Mode||
||01<br><br>Paramétre 13-01|[19] Avertis-|
|R1|02<br><br>Start Event|sement|
||03<br>04<br>Paramétre 13-02<br>Stop Event|[44] Touche<br>Reset|
|R2|05<br>06<br>Paramétre 13-10<br>Comparator<br>Operand|[21] N°<br>avertiss.|
||Paramétre 13-11<br>Comparator<br>Operator|[1] ≈ (égal)*|
||Paramétre 13-12<br>Comparator<br>Value|90|
||Paramétre 13-51<br>SL Controller<br>Event|[22]<br>Comparateur 0|
||Paramétre 13-52<br>SL Controller<br>Action|[32] Déf. sort.<br>dig. A bas|
||Paramétre 5-40 F|[80] Sortie|
||unction Relay|digitale A|
||* = valeur par défaut||

##### Remarques/commentaires :

Si la limite dans la surveillance du signal de retour est dépassée, l’avertissement 90, Surv. codeur apparaît. Le SLC surveille l’avertissement 90, Surv. codeur et s’il devient VRAI, le relais 1 est déclenché.

## 12.11 Configuration de câblage pour une pompe à vitesse fixe/variable

![](_img/p0209-08.png){width=123px}

![](_img/p0209-09.png){width=54px}

![](_img/p0209-10.png){width=54px}

**Illustration 12.5 Schéma de câblage de la pompe à vitesse**

**variable/fixe**

## 12.12 Configuration de câblage pour une alternance de la pompe principale

![](_img/p0209-14.png){width=307px}

**Illustration 12.6 Schéma de câblage d’alternance de la pompe principale**

L’équipement externe peut nécessiter un entretien. Si l’erreur de signal de retour redescend sous la limite en moins de 5 s, le variateur continue à fonctionner et l’avertissement disparaît. Réinitialiser le relais 1 en appuyant sur [Reset] sur le LCP.

**Tableau 12.13 Configuration de câblage pour une**

**configuration de relais avec contrôleur logique avancé**

<span id="page-210"></span>

Chaque pompe doit être connectée à deux contacteurs (K1/K2 et K3/K4) à l’aide d’un verrouillage mécanique. Des relais thermiques ou d’autres dispositifs de protection du moteur contre la surcharge doivent être appliqués conformément à la réglementation locale et/ou aux exigences particulières.

- Les relais 1 (R1) et 2 (R2) sont les relais intégrés au variateur.

- Quand tous les relais sont hors tension, le 1<sup>er</sup> relais intégré actif enclenche le contacteur correspondant à la pompe contrôlée par le relais. Par exemple, le relais 1 démarre le contacteur K1, qui devient la pompe principale.

- K1 bloque K2 via le verrouillage mécanique, évitant que le secteur ne soit connecté à la sortie du variateur (via K1).

- Le contact normalement fermé auxiliaire sur K1 empêche K3 de démarrer.

- Le relais 2 contrôle le contacteur K4 pour le contrôle on/off de la pompe à vitesse fixe.

- Lors de l’alternance, les deux relais sont hors tension et c’est désormais le relais 2 qui est mis sous tension en tant que 1<sup>er</sup> relais.

<span id="page-211"></span>
