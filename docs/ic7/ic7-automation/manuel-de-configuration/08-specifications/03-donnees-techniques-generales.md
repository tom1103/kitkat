# 8.3 Données techniques générales

## 8.3.1 Côté réseau

**Tableau 15: Alimentation réseau**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Fonction</strong></th><th><strong>Données</strong></th></tr>
<tr><td>Tension d’alimentation (triphasée)</td><td>380-500 V CA ±10 %, -15 % à couple réduit, selon le type de moteur.</td></tr>
<tr><td>Types de réseau</td><td>TN, TT, IT (réseaux mis à la terre et non mis à la terre)<br>Pour plus de détails sur les paramètres liés aux types de réseaux, se reporter au guide d’application.</td></tr>
<tr><td>Fréquence d’alimentation</td><td>45-65 Hz</td></tr>
<tr><td>Déséquilibre temporaire maximum entre les phases réseau</td><td>3 % de la tension nominale, selon l’impédance du réseau.</td></tr>
<tr><td>Facteur de puissance réelle (λ)</td><td>≥ 0,9 nominal à charge nominale et alimentation 400 V CA</td></tr>
<tr><td>Facteur de puissance total</td><td>Proche de 1 (&gt; 0,98)</td></tr>
<tr><td rowspan="3">Activation de l’alimentation d’entrée à par-tir d’un variateur déchargé</td><td>Fx02-Fx05 : Maximum 2 fois/min</td></tr>
<tr><td>Fx06-Fx08 : Maximum 1 fois/min</td></tr>
<tr><td>Fx09-Fx12 : Maximum 1 fois toutes les 2 min</td></tr>
<tr><td>Environnement</td><td>Catégorie de surtension III/degré de pollution 2</td></tr>
</table>
</div>

## 8.3.2 Sortie du moteur et données du moteur

**Tableau 16: Sortie du moteur (U, V, W)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Fonction</strong></th><th><strong>Données</strong></th></tr>
<tr><td>Tension de sortie</td><td>0-100 % de la tension d’alimentation</td></tr>
<tr><td>Fréquence de sortie</td><td>0-590 Hz<sup>(1)(1)</sup></td></tr>
</table>
</div>

![](../_img/p0055-13.png){width=702px}

<span id="page-56"></span>

**Tableau 16: Sortie du moteur (U, V, W) - (suite)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Fonction</strong></th><th><strong>Données</strong></th></tr>
<tr><td>Résolution de fréquence</td><td>0,001 Hz</td></tr>
<tr><td>Commutation sur la sortie</td><td>Illimitée</td></tr>
</table>
</div>

_1) Dépend de la tension, du courant et du mode de commande._

## 8.3.3 Caractéristiques de couple

**Tableau 17: Caractéristiques de couple**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Fonction</strong></th><th></th><th><strong>Données</strong></th></tr>
<tr><td rowspan="2">Surcharge faible</td><td>Surcouple</td><td>110 % jusqu’à 60 s toutes les 10 minutes</td></tr>
<tr><td>Couple de crête – Couple de décrochage</td><td>140 % pendant 3 s</td></tr>
<tr><td rowspan="6">Surcharge élevée (à la va-leur nominale HO1)</td><td rowspan="3">Surcouple</td><td>160 % pendant 60 s toutes les 10 minutes (Fx02-Fx04)<sup>(1)(1)</sup></td></tr>
<tr><td>150 % pendant 60 s toutes les 10 minutes (Fx05-Fx08)<sup>(1)</sup></td></tr>
<tr><td>150 % pendant 60 s toutes les 10 minutes (Fx09-Fx12)</td></tr>
<tr><td rowspan="3">Couple de crête – Couple de décrochage</td><td>175-200 % pendant 3 s (Fx02-Fx05)</td></tr>
<tr><td>170 % pendant 3 s (Fx06-Fx08)</td></tr>
<tr><td>170 % pendant 3 s (Fx09-Fx12)</td></tr>
<tr><td rowspan="2">Temps de montée du couple</td><td>FVC+ (contrôle vectoriel du flux)</td><td>1 ms</td></tr>
<tr><td>VVC+ (contrôle vectoriel de tension)</td><td>10 ms</td></tr>
</table>
</div>

_1) Dans les limites thermiques_

## 8.3.4 Caractéristiques de contrôle

Toutes les caractéristiques de contrôle sont basées sur un moteur asynchrone 4 pôles dans les conditions suivantes :

- Le variateur a été configuré avec les données de la plaque signalétique du moteur.

- L’adaptation automatique au moteur a été effectuée.

- Le mode de contrôle moteur a été réglé sur FVC+.

**Tableau 18: Caractéristiques de contrôle**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Fonction</strong></th><th colspan="2"><strong>Données</strong></th></tr>
<tr><td><strong>Aucun retour vitesse</strong></td><td><strong>Avec retour vitesse</strong></td></tr>
<tr><td>Vitesse minimale avec couple nominal</td><td>15 tr/min</td><td>0 tr/min</td></tr>
<tr><td>Vitesse maximale avec puissance nominale</td><td>4 000 tr/min</td><td>4 000 tr/min</td></tr>
<tr><td>Précision de vitesse moyenne</td><td>±5 tr/min</td><td>±0,2 tr/min</td></tr>
<tr><td>Précision de couple moyenne</td><td>±4 %</td><td>±4 %</td></tr>
</table>
</div>

<span id="page-57"></span>

## 8.3.5 E/S de commande

### 8.3.5.1 Vue d’ensemble

Ce chapitre traite des caractéristiques générales des E/S de commande. Le nombre réel d’E/S de commande dépend de la configuration de la section de commande.

La configuration standard des variateurs de fréquence est :

- Alimentation de secours externe 24 V

- Entrée de sécurité double canal, avec isolation galvanique

- Signal de retour STO

Lorsque Basic I/O (+BDBA) est installé, les E/S supplémentaires suivantes sont prises en charge :

- 4 entrées digitales

- 2 E/S digitales (sélectionnées par l’utilisateur)

- 2 entrées analogiques (tension ou courant)

- 1 sortie analogique (courant)

- 2 sorties relais (NF/NO)

- Référence 24 V et 10 V pour les E/S digitales et analogiques

Sauf indication contraire, toutes les entrées et sorties de commande sont isolées galvaniquement PELV de la tension d’alimentation et d’autres bornes haute tension.

### 8.3.5.2 Entrée analogique

Les entrées et sorties de commande sont isolées galvaniquement PELV de la tension d’alimentation et d’autres bornes haute tension, sauf indication contraire.

**Tableau 19: Entrée analogique**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Fonction</strong></th><th><strong>Données</strong></th></tr>
<tr><td>Modes d’entrée</td><td>Courant ou tension<sup>(1)(1)</sup></td></tr>
<tr><td>Mode tension</td><td>Plage de tension : -10 V à 10 V (évolutif)<br>Impédance d’entrée : 10 kΩ<br>Tension maximale : +12 V/-12 V</td></tr>
<tr><td>Mode courant</td><td>• Plage de courant : 0/4-20 mA (échelonnable)<br>• Impédance d’entrée : 200 Ω<br>• Intensité maximale : 24 mA</td></tr>
<tr><td>Résolution</td><td>0,1 % de l’échelle totale</td></tr>
<tr><td>Précision</td><td>1 % de l’échelle totale</td></tr>
<tr><td>Largeur de bande</td><td>440 Hz</td></tr>
<tr><td>Temps de réaction</td><td>&lt; 1 ms</td></tr>
<tr><td>Prise en charge du capteur de température<sup>(2)(2)</sup></td><td>Pt1000, Ni1000, KTY81, KTY82, KTY84, PTC</td></tr>
</table>
</div>

_1) La sélection s’effectue dans le logiciel. Pour plus d’informations, se reporter au guide d’application._

_2) Une isolation externe du capteur est nécessaire pour être conforme à PELV._

<span id="page-58"></span>

### 8.3.5.3 Sortie analogique

Les entrées et sorties de commande sont isolées galvaniquement PELV de la tension d’alimentation et d’autres bornes haute tension, sauf indication contraire.

**Tableau 20: Sortie analogique**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Fonction</strong></th><th><strong>Données</strong></th></tr>
<tr><td>Plage de sortie : Courant</td><td>0/4-20 mA</td></tr>
<tr><td>Résistance de charge minimale à GND</td><td>500 Ω</td></tr>
<tr><td>Résolution</td><td>0,1 % de l’échelle totale</td></tr>
<tr><td>Précision</td><td>1 % de l’échelle totale</td></tr>
<tr><td>Largeur de bande</td><td>440 Hz</td></tr>
<tr><td>Temps de réaction</td><td>&lt; 1 ms</td></tr>
</table>
</div>

### 8.3.5.4 Entrée impulsions/codeur et digitale

Les entrées et sorties de commande sont isolées galvaniquement PELV de la tension d’alimentation et d’autres bornes haute tension, sauf indication contraire.

**Tableau 21: Entrée impulsions/codeur et digitale**

|**Fonction**||**Données**|
|---|---|---|
|Entrée digitale|Logique|PNP ou NPN sélectionnable|
||Niveaux de tension|0/24 V|
||PNP|l<br>« 0 » : <5 V CC|
|||l<br>« 1 » : >11 V CC|
||NPN|l<br>« 0 » : >19 V CC|
|||l<br>« 1 » : <13 V CC|
||Tension maximale autorisée|30 V CC|
||Résistance interne|4,8 kΩ|
|Entrée thermistance|PTC<sup>(1)(1)</sup>|1,5-4 kΩ|
|Entrée codeur/impulsions|Plage de fréquences d’impulsion|0-110 kHz|
||Cycle d’utilisation minimum|40 %|
||Précision|l<br>Résolution de position : 24 bits|
|||l<br>Résolution de vitesse : 24 bits|

_1) Une isolation externe du capteur est nécessaire pour être conforme à la norme PELV._

### 8.3.5.5 Sortie impulsions et digitale

Les entrées et sorties de commande sont isolées galvaniquement PELV de la tension d’alimentation et d’autres bornes haute tension, sauf indication contraire.

**Tableau 22: Sortie impulsions et digitale (24 V)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Fonction</strong></th><th><strong>Données</strong></th></tr>
<tr><td>Niveau de tension</td><td>0/24 V</td></tr>
<tr><td>Charge de sortie maximale (radiateur/source)</td><td>50 mA</td></tr>
<tr><td>Plage de fréquences – Sortie impulsions</td><td>1-100 kHz</td></tr>
</table>
</div>

<span id="page-59"></span>

**Tableau 22: Sortie impulsions et digitale (24 V) - (suite)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Fonction</strong></th><th><strong>Données</strong></th></tr>
<tr><td>Charge maximale</td><td>1 kΩ</td></tr>
<tr><td>Charge capacitive maximale à la fréquence maximale</td><td>10 nF</td></tr>
<tr><td>Précision de la sortie impulsions</td><td>0,1 % de l’échelle totale</td></tr>
<tr><td>Résolution de la sortie impulsions</td><td>&gt;12 bits</td></tr>
</table>
</div>

### 8.3.5.6 Sortie relais

Les relais assurent l’isolation PELV de la tension d’alimentation, d’autres bornes haute tension et le contrôle basse tension.

**Tableau 23: Sortie relais**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Fonction</strong></th><th><strong>Données</strong></th></tr>
<tr><td>Configuration de relais</td><td>SPDT (NO/NF)</td></tr>
<tr><td>Charge max. sur les bornes (AC-1) : Charge résistive</td><td>250 V CA, 2 A</td></tr>
<tr><td>Charge max. sur les bornes (AC-15) : Charge inductive à cosφ=0,4</td><td>250 V CA, 0,2 A</td></tr>
<tr><td>Charge max. sur les bornes (DC-1) : Charge résistive</td><td>80 V CC, 2 A</td></tr>
<tr><td>Charge max. sur les bornes (DC-13) : Charge inductive</td><td>24 V CC, 0,1 A</td></tr>
<tr><td>Charge minimale</td><td>24 V CC, 10 mA<br>24 V CA, 20 mA</td></tr>
<tr><td>Nombre nominal de cycles (à une charge résistive de 2 A)</td><td>400 000 commutations</td></tr>
</table>
</div>

### 8.3.5.7 Tensions auxiliaires

Les variateurs peuvent avoir plusieurs sources d’alimentation, ce qui doit être pris en compte lors de leur utilisation. Pour plus d’informations sur les mesures de sécurité nécessaires, se reporter aux guides d’installation, de sécurité et d’utilisation spécifiques au produit.

Les sorties de tension auxiliaire sont utilisées comme référence pour les entrées analogiques et digitales. Si l’alimentation réseau est coupée, l’entrée auxiliaire 24 V est également utilisée comme source de secours pour les connexions de commande et de bus de terrain. Toutes les tensions de sortie doivent être de classe 2.

**Tableau 24: Tensions auxiliaires**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Fonction</strong></th><th><strong>Données</strong></th></tr>
<tr><td rowspan="2">Alimentation externe 24 V (X61)</td><td>Tension d’alimentation</td><td>24 V ±10 %</td></tr>
<tr><td>Courant d’entrée maximum</td><td>2 A</td></tr>
<tr><td rowspan="2">Sortie 24 V, sécurité fonctionnelle (X31, X32)</td><td>Tension de sortie</td><td>24 V ±15 %</td></tr>
<tr><td>Charge maximale</td><td>100 mA</td></tr>
<tr><td rowspan="2">Sortie 10 V – E/S de base (+BDBA)</td><td>Tension de sortie</td><td>10 V +2 %</td></tr>
<tr><td>Charge maximale</td><td>10 mA</td></tr>
<tr><td rowspan="2">Sortie 24 V – E/S de base (+BDBA)</td><td>Tension de sortie</td><td>24 V ±20 %</td></tr>
<tr><td>Charge maximale</td><td>150 mA</td></tr>
</table>
</div>

<span id="page-60"></span>

## 8.3.6 Sécurité fonctionnelle

### 8.3.6.1 Normes et performances en matière de sécurité fonctionnelle

Toutes les fonctions de sécurité des variateurs de fréquence iC7-Automation répondent aux exigences des normes répertoriées dans ce chapitre. Pour plus de détails sur les fonctions de sécurité fonctionnelle des variateurs de fréquence iC7-Automation, se reporter au _Manuel d’utilisation de la sécurité fonctionnelle des variateurs de fréquence de la série iC7_ .

**Tableau 25: Normes de sécurité fonctionnelle**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Directive ou norme</strong></th><th><strong>Version</strong></th></tr>
<tr><td rowspan="5"><strong>Directives européennes</strong></td><td rowspan="2">Directive Machines (2006/42/CE)</td><td>EN ISO 13849-1:2015, EN ISO 13849-2:2012</td></tr>
<tr><td>EN CEI 61800-5-2:2007</td></tr>
<tr><td rowspan="2">Directive CEM (2014/30/UE)</td><td>EN CEI 61800-3:2018 – second environne-ment</td></tr>
<tr><td>EN CEI 61326-3-1:2017</td></tr>
<tr><td>Directive basse tension (2014/35/UE)</td><td>EN CEI 61800-5-1:2017</td></tr>
<tr><td rowspan="2"><strong>Normes de sécurité</strong></td><td>Sécurité des machines</td><td>EN ISO 13849-1:2015, CEI 60204-1:2018</td></tr>
<tr><td>Sécurité fonctionnelle</td><td>CEI 61508-1:2010, CEI 61508-2:2010,<br>EN CEI 61800-5-2:2017</td></tr>
<tr><td rowspan="2"><strong>Fonction de sécurité</strong></td><td colspan="2"><strong>STO, non évolutif (+BEF1)</strong><br>• EN CEI 61800-5-2:2017 Safe Torque Off (STO)<br>• CEI 60204-1:2018 Catégorie d’arrêt 0</td></tr>
<tr><td colspan="2"><strong>STO, SS1-t, bus de terrain (+BEF2)</strong><br>• EN CEI 61800-5-2:2017 Safe Torque Off (STO), Arrêt de sécurité 1 (SS1-t)<br>• CEI 60204-1:2018 Catégorie d’arrêt 0, Catégorie d’arrêt 1</td></tr>
</table>
</div>

**Tableau 26: Performances de sécurité fonctionnelle**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Données</strong></th><th colspan="2"><strong>Valeur</strong></th></tr>
<tr><td><strong>STO, non évolutif (+BEF1)</strong></td><td><strong>STO, SS1-t, bus de terrain (+BEF2)</strong></td></tr>
<tr><td colspan="3"><strong>CEI 61508:2010</strong></td></tr>
<tr><td>Niveau d’intégrité de sécurité</td><td>Jusqu’à SIL 3</td><td>Jusqu’à SIL 3</td></tr>
<tr><td rowspan="2">Intervalle maximal des test de diagnostic pour le niveau d’intégrité de sécurité associé</td><td colspan="2">SIL 3 : 3 mois</td></tr>
<tr><td colspan="2">SIL 2 : 12 mois</td></tr>
<tr><td>Tolérance aux défaillances du matériel (HFT)</td><td>1</td><td>1</td></tr>
<tr><td>Classement du sous-système</td><td>Type A</td><td>Type B</td></tr>
<tr><td>Probabilité moyenne de pannes dangereuses sur demande (PF-Davg)</td><td>&lt;5-10<sup>-4</sup></td><td>&lt;1,5*10<sup>-4(1)(1)(2)(2)</sup></td></tr>
<tr><td>Fréquence moyenne de pannes dangereuses par heure (1/h) (PFH)</td><td>&lt;8*10<sup>-9</sup></td><td>&lt;7,5*10<sup>-9(1)(2)</sup></td></tr>
<tr><td>Intervalle des essais de validité (T1)</td><td>20 ans</td><td>20 ans</td></tr>
<tr><td>Durée de mission (TM)</td><td>20 ans</td><td>20 ans</td></tr>
<tr><td colspan="3"><strong>ISO 13849-1:2015</strong></td></tr>
<tr><td>Catégorie</td><td>Cat. 3</td><td>Cat. 3</td></tr>
<tr><td>Couverture du test (fonctionnel) de diagnostic</td><td>&gt;90 %</td><td>&gt;90 %</td></tr>
</table>
</div>

<span id="page-61"></span>

**Tableau 26: Performances de sécurité fonctionnelle - (suite)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Données</strong></th><th colspan="2"><strong>Valeur</strong></th></tr>
<tr><td><strong>STO, non évolutif (+BEF1)</strong></td><td><strong>STO, SS1-t, bus de terrain (+BEF2)</strong></td></tr>
<tr><td>Niveau de performance (PL)</td><td>Jusqu’à PL e</td><td>Jusqu’à PL e</td></tr>
<tr><td rowspan="2">Intervalle maximal des tests de diagnostic pour le niveau de per-formance associé</td><td>PL e : 3 mois</td><td>–</td></tr>
<tr><td>PL d : 12 mois</td><td>–</td></tr>
<tr><td>Durée moyenne de fonctionnement avant défaillance (MTTFD)</td><td>Élevée (100 ans par canal)</td><td>Élevée (&gt; 100 ans)</td></tr>
<tr><td>Temps de réaction en cas de défaut (FRT)</td><td>&lt;30 ms</td><td>&lt;40 ms</td></tr>
<tr><td>Temps de réponse (de l’entrée à l’état de sécurité)</td><td>&lt;30 ms<sup>(3)(3)</sup></td><td>&lt;30 ms<sup>(3)</sup></td></tr>
<tr><td>Mode de fonctionnement</td><td>Demande élevée, demande faible</td><td>Demande élevée, demande faible</td></tr>
</table>
</div>

_1) Au niveau de la mer_

_2) Les essais de validité peuvent uniquement être effectués dans les installations Danfoss lorsque le variateur est reconditionné._

_3) Temps de réponse entre l’entrée et la sortie avec des câbles blindés. Sinon, un maximum de 20 ms peut être ajouté à cette valeur dans les conditions CEM les plus défavorables._

### 8.3.6.2 E/S de sécurité fonctionnelle

Les entrées et sorties de commande sont isolées galvaniquement de la tension d’alimentation (PELV) et d’autres bornes haute tension, sauf indication contraire.

**Tableau 27: Entrées digitales 24 V sur les borniers d’E/S de sécurité X31, X32**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Fonction</strong></th><th><strong>Données</strong></th></tr>
<tr><td rowspan="11">Entrée digitale (unilatérale/flottante)</td><td>Logique</td><td>PNP</td></tr>
<tr><td>Niveau de tension</td><td>0-24 V CC</td></tr>
<tr><td>Niveau de tension, 0 logique PNP</td><td>&lt;5 V</td></tr>
<tr><td>Niveau de tension, 1 logique PNP</td><td>&gt;11 V</td></tr>
<tr><td>Tension maximale sur l’entrée au niveau de l’état fonctionnel</td><td>30 V</td></tr>
<tr><td>Tension maximale sur l’entrée au niveau de l’état de sécurité</td><td>60 V</td></tr>
<tr><td>Courant d’entrée</td><td>8 mA &gt; Ic &gt; 5 mA à 24 V</td></tr>
<tr><td>Résistance interne équivalente</td><td>3 kΩ &lt; Ri &lt; 4,7 kΩ à 24 V</td></tr>
<tr><td>Isolation</td><td>Fonctionnel</td></tr>
<tr><td>Protection contre l’inversion de polarité</td><td>Oui</td></tr>
<tr><td>Courant d’entrée maximal à l’état désactivé</td><td>&lt; 2 mA</td></tr>
</table>
</div>

**Tableau 28: Sorties digitales 24 V pour retour STO**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Fonction</strong></th><th><strong>Données</strong></th></tr>
<tr><td>Type de sortie</td><td>Radiateur/source</td></tr>
<tr><td>Tension nominale</td><td>Collecteur ouvert 24 V CC/60 V maximum</td></tr>
<tr><td>Courant nominal</td><td>50 mA</td></tr>
<tr><td>Isolation</td><td>Oui</td></tr>
</table>
</div>

<span id="page-62"></span>

**Tableau 28: Sorties digitales 24 V pour retour STO - (suite)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Fonction</strong></th><th><strong>Données</strong></th></tr>
<tr><td>Protection surcharge</td><td>Oui</td></tr>
<tr><td>Protection contre l’inversion de polarité</td><td>Oui</td></tr>
<tr><td>Tension d’état activé</td><td>&gt;17,4 V</td></tr>
<tr><td>Courant de fuite à l’état désactivé</td><td>0,1 mA</td></tr>
</table>
</div>

## 8.3.7 Carte de l’interface

La carte de l’interface assure une connexion au panneau de commande et aux options d’extension fonctionnelle du variateur de fréquence.

**Tableau 29: Caractéristiques de la carte de l’interface**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Fonction</strong></th><th colspan="2"><strong>Données</strong></th></tr>
<tr><td>Carte mémoire</td><td>Types pris en charge</td><td>microSD, microSDHC, microSDXC</td></tr>
<tr><td rowspan="5">Horloge temps réel</td><td>Format heure</td><td>• Année, mois, jour, jour de la semaine, heures, minutes, secondes<br>• Correction d’année bissextile</td></tr>
<tr><td>Précision</td><td>Supérieur à 30 ppm/2,6 s/jour</td></tr>
<tr><td>Batterie de secours</td><td>Batterie à pile bouton échangeable Panasonic BR1632A (3 V,<br>125 °C).<sup>(1)(1)</sup></td></tr>
<tr><td>Dispositif de surveillance de batterie</td><td>Oui</td></tr>
<tr><td>Durée de vie prévue de la batte-rie</td><td>&gt; 9 ans, selon la température</td></tr>
</table>
</div>

_1) Remplacer la batterie par une batterie Panasonic de type BR1632A/DBN. Seul du personnel qualifié peut remplacer la batterie._

## 8.3.8 Conditions ambiantes

### 8.3.8.1 Vue d’ensemble

Le variateur de fréquence est conçu pour être installé et utilisé dans des environnements protégés contre les intempéries. Les indices de protection disponibles sont :

- IP20/UL type ouvert (châssis FA02-FA12)

- IP21/UL type 1 (châssis FK06-FK12)

- IP54/IP55/UL type 12 (châssis FB09-FB12)

Les conditions sont données pour :

- Transport (voir <u>8.3.8.3 Conditions ambiantes pendant le transport)</u>

- Stockage (voir <u>8.3.8.2 Conditions ambiantes pendant le stockage)</u>

- Fonctionnement (voir <u>8.3.8.4 Conditions ambiantes pendant le fonctionnement)</u>

### 8.3.8.2 Conditions ambiantes pendant le stockage

Les environnements utilisés comme référence pour les critères de conception sont décrits dans la norme CEI 60721-3-1:2019, sauf indication contraire. Les références basées sur la norme CEI/EN 61800-2 sont indiquées entre parenthèses.

<span id="page-63"></span>

**Tableau 30: Conditions ambiantes pendant le stockage**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Fonction</strong></th><th><strong>Données</strong></th></tr>
<tr><td>Température ambiante</td><td>-40...+55 °C (-40...+131 °F), 70 °C (158 °F) pendant 4 mois maxi-mum</td></tr>
<tr><td>Condition climatique</td><td>1K21 (1K4), 95 % maximum sans condensation</td></tr>
<tr><td>Substances chimiquement actives</td><td>1C2 (1C2)</td></tr>
<tr><td>Particules solides (non conductrices)</td><td>1S12 (1S12)</td></tr>
<tr><td>Vibration</td><td>1M11 (1M11)</td></tr>
<tr><td>Chocs</td><td>1M11 (1M11)</td></tr>
<tr><td>Environnement biologique</td><td>1B2 (1B12)</td></tr>
</table>
</div>

### 8.3.8.3 Conditions ambiantes pendant le transport

Les environnements utilisés comme référence pour les critères de conception sont décrits dans la norme CEI 60721-3-2:2018, sauf indication contraire. Les références basées sur la norme CEI/EN 61800-2 sont indiquées entre parenthèses.

**Tableau 31: Conditions ambiantes pendant le transport**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Fonction</strong></th><th><strong>Données</strong></th></tr>
<tr><td>Température ambiante</td><td>-40...+70 °C (-40...+158 °F)</td></tr>
<tr><td>Condition climatique</td><td>2K11 (2K2), 95 % maximum sans condensation</td></tr>
<tr><td>Substances chimiquement actives</td><td>2C2 (2C2)</td></tr>
<tr><td>Particules solides (non conductrices)</td><td>2S5 (2S5)</td></tr>
<tr><td>Vibration</td><td>2M5 (2M5)</td></tr>
<tr><td rowspan="2">Chocs</td><td>2M5 (2M5)</td></tr>
<tr><td>En cas d’installation sur l’équipement : 2M4 (2M4)</td></tr>
<tr><td>Environnement biologique</td><td>2B1 (2B1)</td></tr>
</table>
</div>

### 8.3.8.4 Conditions ambiantes pendant le fonctionnement

Les environnements utilisés comme référence pour les critères de conception sont décrits dans la norme CEI 60721-3-3:2019, sauf indication contraire. Les références basées sur la norme CEI/EN 61800-2 sont indiquées entre parenthèses.

**Tableau 32: Conditions ambiantes pendant le fonctionnement**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Fonction</strong></th><th><strong>Données</strong></th></tr>
<tr><td rowspan="4">Température ambiante</td><td>Moyenne sur 24 heures : -30...+45 °C (-22...+113 °F)<sup>(1)(1)</sup></td></tr>
<tr><td>Fonctionnement pendant 1 heure : -30...+50 °C (-22...+122 °F)<sup>(1)</sup></td></tr>
<tr><td>Avec déclassement : -30...+60 °C (-22...+140 °F)</td></tr>
<tr><td>En mode incendie : -30...+70 °C (-22... +158 °F)</td></tr>
<tr><td>Condition climatique</td><td>3K22 (3K3), 95 % maximum sans condensation<sup>(2)(2)</sup></td></tr>
<tr><td>Substances chimiquement actives</td><td>• C3 (P1) Moyen – variateurs non tropicalisés (3C2)<br>• C4 (P2) Élevé – tropicalisés (3C3)<br>• IP20/UL type ouvert et IP21/UL type 1 installés dans une armoire<br>• IP54/IP55/UL type 12</td></tr>
</table>
</div>

<span id="page-64"></span>

**Tableau 32: Conditions ambiantes pendant le fonctionnement - (suite)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Fonction</strong></th><th><strong>Données</strong></th></tr>
<tr><td>Particules solides (non conductrices)</td><td>3S6 (3S2)</td></tr>
<tr><td>Vibration</td><td>3M12 (3M4)</td></tr>
<tr><td>Chocs</td><td>3M12 (3M4)</td></tr>
<tr><td>Environnement biologique</td><td>3B1 (3B1)</td></tr>
<tr><td rowspan="2">Altitude max. au-dessus du niveau de la mer</td><td>Sans déclassement : 1 000 m (3 300 pi)</td></tr>
<tr><td>Avec déclassement :<br>• Réseaux TN/TT (mis à la terre) : 4 400 m (14 400 pi)<br>• IT (réseaux non mis à la terre) : 2 000 m (6 600 pi) pour conformité PELV.</td></tr>
</table>
</div>

_1) La température maximale est inférieure de 5 °C (9 °F) pour les châssis Fx09-Fx12 en mode surcharge faible._

_2) Assurer un taux maximum de variation de température de 0,1 °C/min pour éviter la condensation._

## 8.3.9 Temps de décharge

Le temps de décharge est le temps nécessaire pour décharger les condensateurs du bus CC du variateur après la déconnexion de toutes les sources d’alimentation externes.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Châssis</strong></th><th><strong>Temps d’attente minimum (min)</strong></th></tr>
<tr><td>Fx02-Fx03</td><td>5</td></tr>
<tr><td>Fx04-Fx08</td><td>15</td></tr>
<tr><td>Fx09-Fx10</td><td>20</td></tr>
<tr><td>Fx11-Fx12</td><td>40</td></tr>
</table>
</div>
