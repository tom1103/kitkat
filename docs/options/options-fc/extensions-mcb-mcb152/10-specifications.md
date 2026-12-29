# 10 Spécifications

|10.1 Consommation||
|---|---|
|Puissance consommée|2 W (puissance consommée équivalente rapportée à VDD)|
|Consommation de courant VCC (5 V)|< 200 mA|
|Consommation de courant VDD (24 V)|<25 mA|
|10.2 Entrées||
|10.2.1 Entrées digitales||
|Nombre d’entrées digitales|4 (2 entrées digitales de sécurité à 2 voies)|
|Plage de tension d’alimentation|0–24 V CC|
|Plage de tension d’alimentation, logique 0|< 5 V CC|
|Plage de tension d’alimentation, logique 1|> 12 V CC|
|Tension d’alimentation (maximum)|28 V CC|
|Courant d’entrée (minimum)|6 mA à Vin= 24 V (courant de précharge, pic de 12 mA)|
|Résistance interne|Environ 4 kΩ|
|Isolation galvanique|Non|
|Protection contre les courts-circuits|Oui|
|Temps de reconnaissance de l’impulsion d’entrée (minimum)|3 ms|
|Durée de l’écart|9 ms|
|Longueur de câble|< 30 m (98,4 pi) (câble blindé ou non), > 30 m (98,4 pi) (câble<br>blindé)|
|10.3 Sortie||
|10.3.1 Sortie digitale (sortie de sécurité)||
|Nombre de sorties|1|
|Tension de sortie basse|<2 V CC|
|Tension de sortie haute|>19,5 V CC|
|Tension de sortie (maximum)|24,5 V CC|
|Courant de sortie nominal (à 24 V)|< 100 mA|
|Courant de sortie nominal (à 0 V)|< 0,5 mA|
|Isolation galvanique|Non|
|Impulsion d’essai de diagnostic|300 µs|
|Protection contre les courts-circuits|Oui|
|Longueur de câble|< 30 m (98,4 pi) (câble blindé)|
|10.3.2 Sortie d’alimentation 24 V||
|Tension d’alimentation|24 V CC (tolérance de tension : +0,5 V CC à -4,5 V CC)|
|Courant de sortie maximal|150 mA|
|Protection contre les courts-circuits|Oui|
|Longueur de câble|< 30 m (98,4 pi) (câble blindé ou non), > 30 m (98,4 pi) (câble<br>blindé)|

<span id="page-68"></span>

![](_img/p0068-02.png){width=68px}

### Spécifications

## 10.4 Autres spécifications

### 10.4.1 Dimensions des câbles de connecteur

|Dimensions des câbles de connecteur|0,75 mm<sup>2</sup>/18 AWG, AEH sans collet en plastique conformément à<br>la norme DIN 46228/1|
|---|---|
|10.4.2 Caractéristiques de réinitialisation||
|Temps de reset manuel|≤ 5 ms (option de sécurité), ≤ 5 ms (variateur), ≤ 10 ms (bus de<br>terrain)|
|Temps d’impulsion de reset manuel|10 µs (option de sécurité et variateur)|
|Temps de réarmement automatique|≤ 4 ms|
|Temps de reset au démarrage|≤ 5 s (paramètre 42-90 Redém. option de sécurité)|
|10.4.3 Temps de réponse||
|Temps de réponse de l’entrée à la sortie<sup>**(1)**</sup>|≤ 2 ms|
|Temps de détection croisée des défauts|≤ 3 ms (à la sortie activée)|
|Temps de surveillance minimum PROFIsafe|67 ms|
|STO par PROFIsafe|23 ms|
|PROFIsafe version 2.4 prise en charge|Oui|
|PROFIdrive version 3.00.4 prise en charge|Oui|

> **1** Les temps de réponse sont uniquement valides pour le VLT® Safety OptionMCB 152 et n’incluent pas la fonction STO du variateur utilisé. L’utilisateur est chargé de calculer les indicateurs/valeurs de sécurité totale du système.

### 10.4.4 Données caractéristiques de sécurité

## R E M A R Q U E

Les données caractéristiques de sécurité sont valides pour toutes les fonctions de sécurité. Au moment de calculer les données des caractéristiques de sécurité, tenir compte de toutes les unités utilisées dans une fonction de sécurité.

**Tableau 25: Directives européennes**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Nom de la directive</strong></th><th><strong>Numéro/description</strong></th></tr>
<tr><td>Directive machine (2006/42/CE)</td><td>EN ISO 13849-1<br>EN CEI 62061<br>EN CEI 61800-5-2</td></tr>
<tr><td>Directive CEM (2014/30/UE)</td><td>EN 50011<br>EN 61000-6-3<br>EN 61800-3</td></tr>
<tr><td>Directive basse tension (2014/35/CE)</td><td>EN 50178<br>EN 61800-5-1</td></tr>
</table>
</div>

**Tableau 26: Normes de sécurité**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Nom de la norme</strong></th><th><strong>Numéro/description</strong></th></tr>
<tr><td>Sécurité des machines</td><td>EN ISO 13849-1<br>CEI 62061<br>CEI 60204-1</td></tr>
</table>
</div>

<span id="page-69"></span>

![](_img/p0069-01.png){width=68px}

### Guide d'installation

### Spécifications

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Nom de la norme</strong></th><th><strong>Numéro/description</strong></th></tr>
<tr><td>Sécurité fonctionnelle</td><td>CEI 61508-1 à -7<br>CEI 61800-5-2<br>CEI 61784-3</td></tr>
</table>
</div>

**Tableau 27: Fonction de sécurité**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>CEI 61800-5-2</strong></th><th><strong>CEI 60204-1</strong></th></tr>
<tr><td>Safe Torque Off (STO)</td><td>Catégorie d’arrêt 0</td></tr>
</table>
</div>

## R E M A R Q U E

Les données figurant dans le Tableau 28 sont uniquement valides pour le VLT® Safety OptionMCB 152 et n’incluent pas la fonction STO du variateur utilisé. L’utilisateur est chargé de calculer les indicateurs/valeurs de sécurité totale du système.

**Tableau 28: Performance de sécurité**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Nom de la performance</strong></th><th><strong>Type/description</strong></th></tr>
<tr><td>Niveau d’intégrité de sécurité</td><td>SIL 2<br>SIL CL2</td></tr>
<tr><td>HFT (CEI 61508)</td><td>Tolérance aux anomalies de matériel = 1</td></tr>
<tr><td>Classement du sous-système</td><td>Type B</td></tr>
<tr><td>Probabilité de défaillance dangereuse par heure</td><td>PFH : 1,52 e-8</td></tr>
<tr><td>Probabilité de défaillance dangereuse à la sollicitation</td><td>PFD : 1,33 e-3</td></tr>
<tr><td>Catégorie</td><td>Cat. 3</td></tr>
<tr><td>Niveau de performance</td><td>PL d (cat. 3)</td></tr>
<tr><td>Durée moyenne de fonctionnement avant défaillance de chaque voie</td><td>MTTFd : 245 ans (haut)</td></tr>
<tr><td>Couverture moyenne du diagnostic</td><td>DCmoy : 86 % (bas)</td></tr>
<tr><td>Pourcentage de défaillance en sécurité</td><td>SFF : 90 %</td></tr>
<tr><td>Intervalle des essais de validité</td><td>20 ans</td></tr>
</table>
</div>

<span id="page-70"></span>

![](_img/p0070-03.png){width=68px}
