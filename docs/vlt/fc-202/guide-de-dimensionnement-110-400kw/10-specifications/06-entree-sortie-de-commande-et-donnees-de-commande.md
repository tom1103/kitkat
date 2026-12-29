# 10.6 Entrée/sortie de commande et données de commande

|Entrées digitales||
|---|---|
|Entrées digitales programmables|4 (6)|
|N° de borne|18, 19, 27<sup>1)</sup>, 29<sup>1)</sup>, 32, 33|
|Logique|PNP ou NPN|
|Niveau de tension|0-24 V CC|
|Niveau de tension, 0 logique PNP|< 5 V CC|
|Niveau de tension, 1 logique PNP|> 10 V CC|
|Niveau de tension, 0 logique NPN|> 19 V CC|
|Niveau de tension, 1 logique NPN|< 14 V CC|
|Tension maximale sur l’entrée|28 V CC|
|Résistance d’entrée, Ri|Environ 4 kΩ|

Toutes les entrées digitales sont isolées galvaniquement de la tension d’alimentation (PELV) et d’autres bornes haute tension. 1) Les bornes 27 et 29 peuvent aussi être programmées comme sorties.

## Entrées analogiques

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Nombre d’entrées analogiques</td><td>2</td></tr>
<tr><td>N° de borne</td><td>53, 54</td></tr>
<tr><td>Modes</td><td>Tension ou courant</td></tr>
<tr><td>Sélection du mode</td><td>Commutateurs A53 et A54</td></tr>
<tr><td>Mode tension</td><td>Commutateur A53/A54 = (U)</td></tr>
<tr><td>Niveau de tension</td><td>-10 à +10 V (échelonnable)</td></tr>
<tr><td>Résistance d’entrée, Ri</td><td>Environ 10 kΩ</td></tr>
<tr><td>Tension maximale</td><td>± 20 V</td></tr>
<tr><td>Mode courant</td><td>Commutateur A53/A54 = (I)</td></tr>
<tr><td>Niveau de courant</td><td>0/4 à 20 mA (échelonnable)</td></tr>
<tr><td>Résistance d’entrée, Ri</td><td>Environ 200 Ω</td></tr>
<tr><td>Courant maximal</td><td>30 mA</td></tr>
<tr><td>Résolution des entrées analogiques</td><td>10 bits (signe +)</td></tr>
<tr><td>Précision des entrées analogiques</td><td>Erreur max. 0,5 % de l’échelle totale</td></tr>
</table>
</div>

<span id="page-115"></span>

## Largeur de bande

100 Hz

Les entrées analogiques sont isolées galvaniquement de la tension d’alimentation (PELV) et d’autres bornes haute tension.

![](../_img/p0115-06.png){width=307px}

**Illustration 10.1 Isolation PELV**

|Entrées impulsions||
|---|---|
|Entrées impulsions programmables|2|
|Nombre de bornes impulsion|29, 33|
|Fréquence maximale aux bornes 29, 33 (activation push-pull)|110 kHz|
|Fréquence maximale aux bornes 29, 33 (collecteur ouvert)|5 kHz|
|Fréquence minimale aux bornes 29, 33|4 Hz|
|Niveau de tension<br>VoirEntrées digitalesauchapitre 10.|6 Entrée/sortie de commande et données de commande|
|Tension maximale sur l’entrée|28 V CC|
|Résistance d’entrée, Ri|Environ 4 kΩ|
|Précision d’entrée d’impulsions (0,1-1 kHz)|Erreur maximale : 0,1 % de l’échelle totale|
|Sortie analogique||
|Nombre de sorties analogiques programmables|1|
|N° de borne|42|
|Plage de courant de la sortie analogique|0/4–20 mA|
|Résistance max. à la masse de la sortie analogique|500Ω|
|Précision de la sortie analogique|Erreur maximale : 0,8 % de l'échelle totale|
|Résolution de la sortie analogique|8 bits|
|La sortie analogique est isolée galvaniquement de la tension d'alimentatio<br>Carte de commande, communication série RS485|n (PELV) et d'autres bornes haute tension.|
|N° de borne|68 (P, TX+, RX+), 69 (N, TX-, RX-)|
|Borne n° 61|Commun des bornes 68 et 69|
|Le circuit de communication série RS485 est séparé fonctionnellement des<br>tension d'alimentation (PELV).|autres circuits centraux et isolé galvaniquement de la|

|Sortie digitale||
|---|---|
|Sorties digitales/impulsionnelles programmables|2|
|N° de borne|27, 29<sup>1)</sup>|
|Niveau de tension à la sortie digitale/en fréquence|0–24 V|
|Courant de sortie max. (récepteur ou source)|40 mA|
|Charge max. à la sortie en fréquence|1 kΩ|
|Charge capacitive max. à la sortie en fréquence|10 nF|
|Fréquence de sortie min. à la sortie en fréquence|0 Hz|
|Fréquence de sortie max. à la sortie en fréquence|32 kHz|
|Précision de la sortie en fréquence|Erreur maximale : 0,1 % de l'échelle totale|
|Résolution des sorties en fréquence|12 bits|
|1) Les bornes 27 et 29 peuvent aussi être programmées comme entrées.||

La sortie digitale est isolée galvaniquement de la tension d'alimentation (PELV) et d'autres bornes haute tension.

<span id="page-116"></span>

## Carte de commande, sortie 24 V CC

N° de borne 12, 13 Charge maximale 200 mA

L’alimentation 24 V CC est isolée galvaniquement de la tension d’alimentation (PELV) tout en ayant le même potentiel que les entrées et sorties analogiques et digitales.

|Sorties relais||
|---|---|
|Sorties relais programmables|2|
|Section max. des bornes de relais|2,5 mm² (12 AWG)|
|Section min. des bornes de relais|0,2 mm² (30 AWG)|
|Longueur de fil dénudé|8 mm (0,3 po)|
|**N° de borne relais 01**|1-3 (interruption), 1-2 (établissement)|
|Charge maximale sur les bornes (CA-1)<sup>1)</sup>sur 1-2 (NO) (charge résistive)<sup>2), 3)</sup>|400 V CA, 2 A|
|Charge maximale sur les bornes (CA-15)<sup>1)</sup>sur 1-2 (NO) (charge inductive à cosφ0,4)|240 V CA, 0,2 A|
|Charge maximale sur les bornes (CC-1)<sup>1)</sup>sur 1-2 (NO) (charge résistive)|80 V CC, 2 A|
|Charge maximale sur les bornes (CC-13)<sup>1)</sup>sur 1-2 (NO) (charge inductive)|24 V CC, 0,1 A|
|Charge maximale sur les bornes (CA-1)<sup>1)</sup>sur 1-3 (NF) (charge résistive)|240 V CA, 2 A|
|Charge maximale sur les bornes (CA-15)<sup>1)</sup>sur 1-3 (NF) (charge inductive à cosφ0,4)|240 V CA, 0,2 A|
|Charge maximale sur les bornes (CC-1)<sup>1)</sup>sur 1-3 (NF) (charge résistive)|50 V CC, 2 A|
|Charge maximale sur les bornes (CC-13)<sup>1)</sup>sur 1-3 (NF) (charge inductive)|24 V CC, 0,1 A|
|Charge minimale sur les bornes sur 1-3 (NF), 1-2 (NO)|24 V CC 10 mA, 24 V CA 2 mA|
|Environnement conforme à la norme EN 60664-1<br>Catégorie de surtension III/degré de pollution 2||
|**N° de borne relais 02**|4-6 (interruption), 4-5 (établissement)|
|Charge maximale sur les bornes (CA-1)<sup>1)</sup>sur 4-5 (NO) (charge résistive)<sup>2), 3)</sup>|400 V CA, 2 A|
|Charge maximale sur les bornes (CA-15)<sup>1)</sup>sur 4-5 (NO) (charge inductiveàcosφ0,4)|240 V CA, 0,2 A|
|Charge maximale sur les bornes (CC-1)<sup>1)</sup>sur 4-5 (NO) (charge résistive)|80 V CC, 2 A|
|Charge maximale sur les bornes (CC-13)<sup>1)</sup>sur 4-5 (NO) (charge inductive)|24 V CC, 0,1 A|
|Charge maximale sur les bornes (CA-1)<sup>1)</sup>sur 4-6 (NF) (charge résistive)|240 V CA, 2 A|
|Charge maximale sur les bornes (CA-15)<sup>1)</sup>sur 4-6 (NF) (charge inductiveàcosφ0,4)|240 V CA, 0,2 A|
|Charge maximale sur les bornes (CC-1)<sup>1)</sup>sur 4-6 (NF) (charge résistive)|50 V CC, 2 A|
|Charge maximale sur les bornes (CC-13)<sup>1)</sup>sur 4-6 (NF) (charge inductive)|24 V CC, 0,1 A|
|Charge minimale sur les bornes sur 4-6 (NF), 4-5 (NO)|24 V CC 10 mA, 24 V CA 2 mA|
|Environnement conforme à la norme EN 60664-1<br>Catégorie de surtension III/degré de pollution 2||
|Les contacts de relais sont isolés galvaniquement du reste du circuit par une isolation ren<br>1) CEI 60947 parties 4 et 5.<br>2) Catégorie de surtension II.<br>3) Applications UL 300 V CA 2 A.|forcée (PELV).|
|Carte de commande, sortie +10 V CC||
|N° de borne|50|
|Tension de sortie|10,5 V±0,5 V|
|Charge maximale<br>L'alimentation 10 V CC est isolée galvaniquement de la tension d'alimentation (PELV) et d|25 mA<br>'autres bornes haute tension.|
|Caractéristiques de contrôle||
|Résolution de fréquence de sortie à 0-1 000 Hz|±0,003 Hz|
|<br>Temps de réponse système (bornes 18, 19, 27, 29, 32, 33)|≤2 m/s|
|<br>Plage de commande de vitesse (boucle ouverte)|1:100 de la vitesse synchrone|
|Précision de vitesse (boucle ouverte)<br>30-4 000|tr/min : erreur maximum de±8 tr/min|
|Toutes les caractéristiques de contrôle sont basées sur un moteur asynchrone 4 pôles.||
|Performance de la carte de commande||
|Intervalle de balayage|5 M/S|

<span id="page-117"></span>

Carte de commande, communication série USB Norme USB Fiche USB

1.1 (pleine vitesse) Fiche dispositif USB de type B

**AVIS!**

**La connexion au PC est réalisée via un câble USB standard hôte/dispositif.**

**La connexion USB est isolée galvaniquement de la tension d’alimentation (PELV) et d’autres bornes haute tension. La connexion USB n’est pas isolée galvaniquement de la terre de protection. Utiliser uniquement un ordinateur portable ou de bureau isolé en tant que connexion au connecteur USB sur le variateur ou un câble/convertisseur USB isolé.**
