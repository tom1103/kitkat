# 380-500 V

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Modèle</strong></th><th><strong>Longueur de</strong><br><strong>câble</strong><br><strong>[m (pi)]</strong></th><th><strong>Tension secteur</strong><br><strong>[V]</strong></th><th><strong>Temps</strong><br><strong>de montée</strong><br><strong>[</strong>µ<strong>s]</strong></th><th><strong>Pic de tension</strong><br><strong>[V]</strong></th><th><strong>dU/dt [V/</strong>µ<strong>s]</strong></th></tr>
<tr><td rowspan="4">P250-P800<br>(380-500 V)</td><td>30 (98,5)</td><td>500</td><td>0,71</td><td>1165</td><td>1389</td></tr>
<tr><td>30 (98,5)</td><td>500<sup>1)</sup></td><td>0,80</td><td>906</td><td>904</td></tr>
<tr><td>30 (98,5)</td><td>400</td><td>0,61</td><td>942</td><td>1233</td></tr>
<tr><td>30 (98,5)</td><td>400<sup>1)</sup></td><td>0,82</td><td>760</td><td>743</td></tr>
</table>
</div>

**Tableau 10.39 dU/dt Boîtiers E1-E2 et F1-F13, 380-500 V**

1) Avec filtre dU/dt Danfoss

## 525-690 V

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Modèle</strong></th><th><strong>Longueur de</strong><br><strong>câble</strong><br><strong>[m (pi)]</strong></th><th><strong>Tension secteur</strong><br><strong>[V]</strong></th><th><strong>Temps</strong><br><strong>de montée</strong><br><strong>[</strong>µ<strong>s]</strong></th><th><strong>Pic de tension</strong><br><strong>[V]</strong></th><th><strong>dU/dt [V/</strong>µ<strong>s]</strong></th></tr>
<tr><td rowspan="3">P355-P1M2<br>(525-690 V)</td><td>30 (98,5)</td><td>690</td><td>0,57</td><td>1611</td><td>2261</td></tr>
<tr><td>30 (98,5)</td><td>575</td><td>0,25</td><td>–</td><td>2510</td></tr>
<tr><td>30 (98,5)</td><td>690<sup>1)</sup></td><td>1,13</td><td>1629</td><td>1150</td></tr>
</table>
</div>

**Tableau 10.40 dU/dt Boîtiers E1-E2 et F1-F13, 525-690 V**

1) avec filtre dU/dt Danfoss.

## 10.15 Vue d'ensemble de la compatibilité électromagnétique (CEM)

Les dispositifs électriques génèrent des interférences et sont affectés par les interférences d'autres sources générées. La compatibilité électromagnétique (CEM) de ces effets dépend de la puissance et des caractéristiques des harmoniques des dispositifs.

L'interaction incontrôlée entre les dispositifs électriques d'un système peut dégrader la compatibilité et altérer le fonctionnement fiable. Les interférences prennent la forme des éléments suivants :

- décharges électrostatiques ;

- fluctuations de tension rapides ;

- interférences haute fréquence.

Les rafales sont généralement produites à des fréquences comprises entre 150 kHz et 30 MHz. Les interférences en suspension dans l'air émanant du système d'entraînement (30 MHz-1 GHz) sont notamment générées par l'onduleur, le câble du moteur et le moteur.

Les courants de fuite sont imputables aux courants capacitifs affectant le câble du moteur et au rapport dU/dt élevé de la tension du moteur. Voir l'Illustration 10.27. Les câbles de moteur blindés ont une capacitance plus élevée entre les fils de phase et le blindage, et entre le blindage et la terre. Cette capacitance accrue des câbles, associée à une autre capacitance parasite et à l'inductance du moteur, change la signature d'émission électromagnétique produite par l'unité. Ce changement de signature d'émission électromagnétique se produit principalement dans les émissions inférieures à 5 MHz. La majeure partie du courant de fuite (I1) est renvoyée vers l'unité par le PE (I3), ce qui ne laisse qu'un faible champ électromagnétique (I4) émis par le câble blindé du moteur. Le blindage réduit l'interférence rayonnée mais augmente les interférences basse fréquence sur le secteur.

<span id="page-188"></span>

## Considérations relatives à ...

![](../_img/p0188-03.png){width=628px}

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1</td><td>Fil de terre</td><td>Cs</td><td>Chemins de dérivation de capacitance parasite possibles (varient selon les installations)</td></tr>
<tr><td>2</td><td>Blindage</td><td>I1</td><td>Courant de fuite de mode commun</td></tr>
<tr><td>3</td><td>Alimentation secteur CA</td><td>I2</td><td>Câble de moteur blindé</td></tr>
<tr><td>4</td><td>Variateur</td><td>I3</td><td>Terre de sécurité (quatrième conducteur dans les câbles de moteur)</td></tr>
<tr><td>5</td><td>Câble de moteur blindé</td><td>I4</td><td>Courant de mode commun imprévu</td></tr>
<tr><td>6</td><td>Moteur</td><td>–</td><td>–</td></tr>
</table>
</div>

**Illustration 10.27 Modèle électrique montrant les courants de fuite possibles**

## 10.15.1 Résultats des essais CEM

Les résultats des essais suivants ont été obtenus avec un variateur (avec des options, le cas échéant), un câble de commande blindé, un boîtier de commande doté d'un potentiomètre, un moteur et un câble de moteur blindé.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Filtre de type RFI</strong></th><th></th><th colspan="3"><strong>Émission transmise</strong></th><th colspan="3"><strong>Émission par rayonnement</strong></th></tr>
<tr><td rowspan="2"><strong>Normes et exigences</strong></td><td><strong>la norme EN 55011</strong></td><td><strong>Classe B</strong> Habitat, commerce et industrie légère</td><td><strong>Classe A groupe 1</strong> Environ-nement industriel</td><td><strong>Classe A groupe 2</strong> Environ-nement industriel</td><td><strong>Classe B</strong> Habitat, commerce et industrie légère</td><td><strong>Classe A groupe 1</strong> Environnement industriel</td><td><strong>Classe A groupe 2</strong> Environnement industriel</td></tr>
<tr><td><strong>EN/CEI 61800-3</strong></td><td><strong>Catégorie C1</strong> Environ-nement premier, habitat et commerce</td><td><strong>Catégorie C2</strong> Environ-nement premier, habitat et commerce</td><td><strong>Catégorie C3</strong> Environ-nement second, industriel</td><td><strong>Catégorie C1</strong> Environnement premier, habitat et commerce</td><td><strong>Catégorie C2</strong> Environnement premier, habitat et commerce</td><td><strong>Catégorie C3</strong> Environnement premier, habitat et commerce</td></tr>
<tr><td colspan="8"><strong>H2</strong></td></tr>
<tr><td rowspan="2">FC 302</td><td>90-500 kW 380-500 V</td><td>Non</td><td>Non</td><td>150 m (492 pi)</td><td>Non</td><td>Non</td><td>Oui</td></tr>
<tr><td>90-710 kW 525-690 V</td><td>Non</td><td>Non</td><td>150 m (492 pi)</td><td>Non</td><td>Non</td><td>Oui</td></tr>
<tr><td colspan="8"><strong>H4</strong></td></tr>
</table>
</div>

<span id="page-189"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Filtre de type RFI</strong></th><th></th><th colspan="3"><strong>Émission transmise</strong></th><th colspan="3"><strong>Émission par rayonnement</strong></th></tr>
<tr><td rowspan="2">FC 302</td><td>90-500 kW 380-500 V</td><td>Non</td><td>150 m (492 pi)</td><td>150 m (492 pi)</td><td>Non</td><td>Oui</td><td>Oui</td></tr>
<tr><td>90-710 kW 525-690 V</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
</table>
</div>

**Tableau 10.41 Résultats des essais CEM (émission, immunité)**

## 10.15.2 Conditions d’émission

Conformément à la norme produit CEM EN/CEI 61800-3:2004 pour les variateurs à vitesse variable, les conditions CEM dépendent de l’environnement d’installation du variateur. Ces environnements ainsi que les conditions d’alimentation de tension secteur sont définis dans le Tableau 10.42.

Le variateur satisfait aux exigences CEM décrites dans la norme CEI/EN 61800-3 (2004)+AM1 (2011), catégorie C3, pour les équipements ayant un appel de courant supérieur à 100 A par phase, installé dans l’environnement second. Les essais de conformité sont réalisés avec un câble de moteur blindé de 150 m (492 pi).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Catégorie (EN 61800-3)</strong></th><th><strong>Déﬁnition</strong></th><th><strong>Émission transmise</strong><br><strong>(EN 55011)</strong></th></tr>
<tr><td>C1</td><td>Environnement premier (habitat et commerce) avec une tension d’alimentation inférieure à 1 000 V.</td><td>Classe B</td></tr>
<tr><td>C2</td><td>Environnement premier (habitat et commerce) avec une tension d’alimentation inférieure à 1 000 V, qui n’est ni enﬁchable ni amovible, et dans lequel il est prévu que le système soit installé ou mis en service par un professionnel.</td><td>Classe A groupe 1</td></tr>
<tr><td>C3</td><td>Environnement second (industriel) avec une tension d’alimentation inférieure à<br>1 000 V.</td><td>Classe A groupe 2</td></tr>
<tr><td>C4</td><td>Environnement second avec les éléments suivants :<br><strong>•</strong> <sup>tension d’alimentation supérieure ou égale à 1 000 V ;</sup><br><strong>•</strong> <sup>courant nominal supérieur ou égal à 400 A ;</sup><br><strong>•</strong> <sup>à utiliser dans des systèmes complexes.</sup></td><td>Aucune limite.<br>Un plan CEM doit être eﬀectué.</td></tr>
</table>
</div>

**Tableau 10.42 Conditions d’émission**

Lorsque les normes d’émissions génériques sont utilisées, les variateurs doivent être conformes aux limites indiquées dans le Tableau 10.43.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Environnement</strong></th><th><strong>Norme générique</strong></th><th><strong>Condition d’émission par conduction selon les limites indiquées dans la norme EN 55011</strong></th></tr>
<tr><td>Environnement premier (habitat et commerce)</td><td>Norme EN/CEI 61000-6-3 concernant les émissions dans les environnements résidentiels, commerciaux et de l’industrie légère.</td><td>Classe B</td></tr>
<tr><td>Environnement second (environnement industriel)</td><td>Norme EN/CEI 61000-6-4 concernant les émissions dans les environnements industriels.</td><td>Classe A groupe 1</td></tr>
</table>
</div>

**Tableau 10.43 Limites de la norme générique d’émission**

<span id="page-190"></span>

## 10.15.3 Conditions d'immunité

Les conditions d'immunité des variateurs dépendent de l'environnement d'installation. Les exigences sont plus strictes pour l'environnement industriel que pour les environnements résidentiels et commerciaux. Tous les variateurs Danfoss sont conformes aux exigences des environnements industriels et résidentiels/commerciaux.

Pour documenter l'immunité contre les rafales transitoires, les essais suivants d'immunité ont été réalisés sur un variateur (avec options, le cas échéant), un câble de commande blindé et un boîtier de commande avec potentiomètre, un câble de moteur et un moteur. Les essais ont été effectués selon les normes de base suivantes. Pour plus de détails, voir le Tableau 10.44.

- **EN 61000-4-2 (CEI 61000-4-2) :** décharges électrostatiques (DES). Simulation de l'influence des décharges électrostatiques générées par le corps humain.

- **EN 61000-4-3 (CEI 61000-4-3) :** champ électromagnétique rayonné à modulation d'amplitude. Simulation de l'influence des radars, matériels de radiodiffusion et appareils de communication mobiles.

- **EN 61000-4-4 (CEI 61000-4-4) :** rafales. Simulation d'interférences provoquées par la commutation d'un contacteur, d'un relais ou de dispositifs analogues.

- **EN 61000-4-5 (CEI 61000-4-5) :** transitoires. Simulation de transitoires provoquées par la foudre dans des installations à proximité.

- **EN 61000-4-6 (CEI 61000-4-6) :** mode commun RF. simulation de l'influence d'équipement de transmission connecté par des câbles de raccordement.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Norme de base</strong></th><th><strong>Salves</strong><br><strong>CEI 61000-4-4</strong></th><th><strong>Surtension CEI 61000-4-5</strong></th><th><strong>Décharge électro-statique CEI 61000-4-2</strong></th><th><strong>Champ électromagnétique par rayonnement</strong><br><strong>CEI 61000-4-3</strong></th><th><strong>Tension mode commun RF CEI 61000-4-6</strong></th></tr>
<tr><td><strong>Critère d'acceptation</strong></td><td><strong>B</strong></td><td><strong>B</strong></td><td><strong>B</strong></td><td><strong>A</strong></td><td><strong>A</strong></td></tr>
<tr><td>Bus</td><td>4 kV CM</td><td>2 kV/2 Ω DM<br>4 kV/12 Ω CM</td><td>–</td><td>–</td><td>10 VRMS</td></tr>
<tr><td>Moteur</td><td>4 kV CM</td><td>4 kV/2 Ω<sup>1)</sup></td><td>–</td><td>–</td><td>10 VRMS</td></tr>
<tr><td>Frein</td><td>4 kV CM</td><td>4 kV/2 Ω<sup>1)</sup></td><td>–</td><td>–</td><td>10 VRMS</td></tr>
<tr><td>Répartition de la charge</td><td>4 kV CM</td><td>4 kV/2 Ω<sup>1)</sup></td><td>–</td><td>–</td><td>10 VRMS</td></tr>
<tr><td>Fils de commande</td><td>2 kV CM</td><td>2 kV/2 Ω<sup>1)</sup></td><td>–</td><td>–</td><td>10 VRMS</td></tr>
<tr><td>Bus standard</td><td>2 kV CM</td><td>2 kV/2 Ω<sup>1)</sup></td><td>–</td><td>–</td><td>10 VRMS</td></tr>
<tr><td>Fils du relais</td><td>2 kV CM</td><td>2 kV/2 Ω<sup>1)</sup></td><td>–</td><td>–</td><td>10 VRMS</td></tr>
<tr><td>Options d'application/bus</td><td>2 kV CM</td><td>2 kV/2 Ω<sup>1)</sup></td><td>–</td><td>–</td><td>10 VRMS</td></tr>
<tr><td>Câble LCP</td><td>2 kV CM</td><td>2 kV/2 Ω<sup>1)</sup></td><td>–</td><td>–</td><td>10 VRMS</td></tr>
<tr><td>Alimentation externe 24 V CC</td><td>2 V CM</td><td>0,5 kV/2 Ω DM 1 kV/12 Ω CM</td><td>–</td><td>–</td><td>10 VRMS</td></tr>
<tr><td>Boîtier</td><td>–</td><td>–</td><td>8 kV AD 6 kV CD</td><td>10 V/m</td><td>–</td></tr>
</table>
</div>

**Tableau 10.44 Schéma d'immunité CEM, plage de tension : 380-480/500 V, 525-600 V, 525-690 V**

1) Injection sur le blindage de câble.

AD : rejet d'air ; CD : décharge de contact ; CM : mode commun ; DM : mode différentiel.

<span id="page-191"></span>

## 10.15.4 Compatibilité CEM

**AVIS!**

## RESPONSABILITÉ DE L'OPÉRATEUR

**Conformément à la norme EN 61800-3 relative aux systèmes de variateur à vitesse variable, l'opérateur a pour responsabilité de veiller à la conformité CEM. Les fabricants peuvent offrir des solutions d'exploitation conformes à la norme. Les opérateurs sont chargés d'appliquer ces solutions et de payer les coûts associés.**

Il existe deux options pour assurer la compatibilité électromagnétique.

- Éliminer ou réduire au minimum les interférences émises à la source.

- Améliorer l'immunité aux interférences des dispositifs affectés par cette réception.

## Filtres RFI

L'objectif est d'obtenir des systèmes qui fonctionnent de façon stable sans interférences radioélectriques entre les composants. Pour atteindre un niveau d'immunité élevé, utiliser des variateurs équipés de filtres RFI haute qualité.

![](../_img/p0191-11.png){width=319px}

- 1 Transformateurs de courant 2 Isolation galvanique de l'interface de bus standard RS485 3 Commande de gâchette des hacheurs de freinage (IGBT) 4 Alimentation (SMPS), isolation du signal de V CC incluse, indiquant la tension du circuit intermédiaire

- 5 Isolation galvanique de l'option de secours de 24 V 6 Coupleur optoélectronique, module de freinage (en option) 7 Courant d'appel interne, RFI et circuits de mesure de la température.

- 8 Relais clients

**Illustration 10.28 Isolation galvanique**

**AVIS!**

## INTERFÉRENCES RADIOÉLECTRIQUES

**Dans un environnement résidentiel, ce produit peut provoquer des interférences radioélectriques, auquel cas des mesures d'atténuation supplémentaires peuvent être requises.**

**Conformité en matière d'isolation galvanique et de PELV** Toutes les bornes de relais et de commande des variateurs E1h-E4h sont conformes à la norme PELV (à l'exception des unités au sol sur trépied supérieures à 400 V).

L'isolation galvanique est obtenue en respectant les exigences en matière d'isolation renforcée avec les lignes de fuite et les distances correspondantes. Ces exigences sont décrites dans la norme EN 61800-5-1.

L'isolation électrique est fournie comme indiqué (voir l'Illustration 10.28). Les composants décrits sont conformes aux exigences en matière d'isolation galvanique et PELV.
