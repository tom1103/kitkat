# 2.6 Émissions et immunité CEM

## 2.6.1 Généralités concernant les émissions CEM

Les transitoires en salves sont transmises à des fréquences comprises entre 150 kHz et 30 MHz. Des interférences rayonnées émanant du système du variateur de fréquence (30 MHz-1 GHz) sont générées par le variateur de fréquence, le câble du moteur et le moteur.

Les courants de fuite sont imputables aux courants capacitifs affectant le câble du moteur et au rapport dU/dt élevé de la tension du moteur.

L'utilisation d'un câble de moteur blindé augmente le courant de fuite (voir l'Illustration 2.27) car les câbles blindés ont une capacitance par rapport à la terre supérieure à celle des câbles non blindés. L'absence de filtrage du courant de fuite se traduit par une perturbation accentuée du réseau dans la plage d'interférence radioélectrique inférieure à 5 MHz environ. Étant donné que le courant de fuite (I1) est renvoyé vers l'unité par le blindage (I3), il n'y a qu'un faible champ électromagnétique (I4) émis par le câble de moteur blindé.

Le blindage réduit l'interférence rayonnée mais augmente les interférences basse fréquence sur le secteur. Relier le blindage de câble du moteur aux boîtiers du variateur de fréquence et du moteur. Pour cela, il convient d'utiliser des brides pour blindage intégrées afin d'éviter des extrémités blindées torsadées (queues de cochon). Les brides pour blindage augmentent l'impédance du blindage à des fréquences élevées, ce qui réduit l'effet du blindage et accroît le courant de fuite (I4). Monter le blindage sur le boîtier aux deux extrémités si un câble blindé est utilisé aux fins suivantes :

- Bus de terrain

- Réseau

- Relais

- Câble de commande

- Interface signal

- Frein

<span id="page-40"></span>

Dans certaines situations, il peut toutefois s'avérer nécessaire d'interrompre le blindage pour éviter les boucles de courant.

![](../_img/p0040-04.png){width=649px}

**Illustration 2.27 Émission CEM**

En cas de raccordement du blindage sur une plaque de montage du variateur de fréquence, utiliser une plaque métallique afin de pouvoir renvoyer les courants de blindage vers l'unité. Il importe d'assurer un bon contact électrique à partir de la plaque de montage à travers les vis de montage et jusqu'au châssis du variateur de fréquence.

En cas d'utilisation de câbles non blindés, certaines exigences en matière d'émission ne sont pas respectées mais les exigences d'immunité sont respectées.

Utiliser des câbles de moteur et de la résistance de freinage aussi courts que possible pour réduire le niveau d'interférences émises par le système dans son ensemble (unité et installation). Éviter de placer les câbles secteur, du moteur et de la résistance de freinage à côté de câbles sensibles aux perturbations. Les interférences radioélectriques supérieures à 50 MHz (rayonnées) sont générées en particulier par les composants électroniques de commande.

<span id="page-41"></span>

## 2.6.2 Émission CEM

Les résultats des essais donnés dans le Tableau 2.13 ont été obtenus sur un système regroupant un variateur de fréquence (avec plaque de montage), un moteur et des câbles de moteur blindés.

|**Type de**<br>**filtre**<br>**(interne)**|**Tension d'ali**<br>|**mentation/puis**<br>|**sance nominale**|**Classe A2/E**<br>|**N 55011**<br>|**Classe A1**<br>|**/EN 55011**|**Classe B/**<br>|**EN 55011**|
|---|---|---|---|---|---|---|---|---|---|
||**3 x**<br>**380-480 V**|**3 x**<br>**200-240 V**|**1 x 200-240 V**|**Par**<br>**conduction**|**Rayonnée**<br>**s**|**Par**<br>**conduction **|<sup>**Rayonnées**</sup>|**Par**<br>**conduction **|<sup>**Rayonnées**</sup>|
||0,37-22 kW<br>(0,5-30 HP)|–|–|25 m (82 pi)|Oui<sup>1)</sup>|–|–|–|–|
|Filtre A2|–|0,37-4 kW<br>(0,5-5,4 HP)|–|25 m (82 pi)|Oui<sup>1)</sup>|–|–|–|–|
||–|–|0,37-2,2 kW<br>(0,5-3 HP)|–|–|–|–|–|–|
||0,37-7,5 kW<br>(0,5-10 HP)|–|–|25 m (82 pi)|Oui<sup>1)</sup>|25 m<br>(82 pi)|Oui|–|–|
|Filtre A1|11-22 kW<br>(15-30 HP)|–|–|50 m (164 pi)|Oui<sup>1)</sup>|50 m<br>(164 pi)|Oui|–|–|
||–|–|0,37-2,2 kW<br>(0,5-3 HP)|40 m (131 pi)|Oui<sup>1)</sup>|40 m<br>(131 pi)|Oui|15 m<br>(49,2 pi)|–|
|Vis CEM|0,37-22 kW<br>(0,5-30 HP)|–|–|–|–|–|–|–|–|
|du<br>filtre A2|–|0,37-4 kW<br>(0,5-5,4 HP)|–|–|–|–|–|–|–|
|retirée<sup>2)</sup>|–|–|0,37-2,2 kW<br>(0,5-3 HP)|–|–|–|–|–|–|
|Vis CEM|0,37-7,5 kW<br>(0,5-10 HP)|–|–|5 m (16,4 pi)|Oui<sup>1)</sup>|–|–|–|–|
|du<br>filtre A1|11-22 kW<br>(15-30 HP)|–|–|5 m (16,4 pi)|Oui<sup>1)</sup>|–|–|–|–|
|retirée<sup>2)</sup>|–|–|0,37-2,2 kW<br>(0,5-3 HP)|5 m (16,4 pi)|Oui<sup>1)</sup>|–|–|–|–|

**Tableau 2.13  Émission CEM (type de filtre : interne)**

1) La plage de fréquences allant de 150 kHz à 30 MHz n'est pas harmonisée entre les normes CEI/EN 61800-3 et EN 55011 et n'est pas obligatoirement incluse.

2) Courant de fuite à la terre faible. Compatible avec un fonctionnement sur ELCB/secteur IT.

Les résultats des essais donnés dans le Tableau 2.14 ont été obtenus sur un système regroupant un variateur de fréquence (avec plaque de montage), un filtre externe, un moteur et des câbles de moteur blindés. Le variateur de fréquence triphasé 380-480 V doit être accompagné d'un filtre interne A1.

<span id="page-42"></span>

|**Type de**<br>**filtre**<br>**(externe)**|**Tension d'alim**|**entation/puis**|**sance nominale**|**Classe A2/E**|**N 55011**<br>|**Classe A1**|**/EN 55011**|**Classe B/**|**EN 55011**|
|---|---|---|---|---|---|---|---|---|---|
||**3 x**<br>**380-480 V**|**3 x**<br>**200-240 V**|**1 x 200-240 V**|**Par**<br>**conduction**|**Rayonnée**<br>**s**|**Par**<br>**conduction **|<sup>**Rayonnées**</sup>|**Par**<br>**conduction **|<sup>**Rayonnées**</sup>|
||0,37-22 kW<br>(0,5-30 HP)|–|–|100 m (328 pi)|Oui<sup>1)</sup>|100 m<br>(328 pi)|Oui|25 m<br>(82 pi)|–|
|Filtre CEM|–|0,37-4 kW<br>(0,5-5,4 HP)|–|–|–|–|–|–|–|
||–|–|0,37-2,2 kW<br>(0,5-3 HP)|100 m (328 pi)|Oui<sup>1)</sup>|100 m<br>(328 pi)|Oui|40 m<br>(131 pi)|–|
||0,37-7,5 kW<br>(0,5-10 HP)|–|–|–|–|–|–|–|–|
|Filtre|11-22 kW<br>(15-30 HP)|–|–|150 m (492 pi)|Oui<sup>1)</sup>|40 m<br>(131 pi)|Oui|–|–|
|dU/dt|–|0,37-4 kW<br>(0,5-5,4 HP)|–|–|–|–|–|–|–|
||–|–|0,37-2,2 kW<br>(0,5-3 HP)|–|–|–|–|–|–|
||0,37-7,5 kW<br>(0,5-10 HP)|–|–|50 m (164 pi)|Oui<sup>1)</sup>|50 m<br>(164 pi)|Oui|–|–|
||11-15 kW<br>(15-20 HP)|–|–|150 m (492 pi)|Oui<sup>1)</sup>|50 m<br>(164 pi)|Oui|–|–|
|Filtre<br>sinus|18,5-22 kW<br>(25-30 HP)|–|–|150 m (492 pi)|Oui<sup>1)</sup>|100 m<br>(328 pi)|Oui|–|–|
||–|0,37-4 kW<br>(0,5-5,4 HP)|–|–|–|–|–|–|–|
||–|–|0,37-2,2 kW<br>(0,5-3 HP)|50 m (164 pi)|Oui<sup>1)</sup>|50 m<br>(164 pi)|Oui|–|–|
||0,37-15 kW<br>(0,5-20 HP)|–|–|150 m (492 pi)|Oui<sup>1)</sup>|100 m<br>(328 pi)|Oui|–|–|
|Filtre CEM<br>|18,5-22 kW<br>(25-30 HP)|–|–|–|–|–|–|–|–|
|+<br>filtre sinus|–|0,37-4 kW<br>(0,5-5,4 HP)|–|–|–|–|–|–|–|
||–|–|0,37-2,2 kW<br>(0,5-3 HP)|150 m (492 pi)|Oui<sup>1)</sup>|100 m<br>(328 pi)|Oui|–|–|

**Tableau 2.14  Émission CEM (type de filtre : externe)**

1) La plage de fréquences allant de 150 kHz à 30 MHz n'est pas harmonisée entre les normes CEI/EN 61800-3 et EN 55011 et n'est pas obligatoirement incluse.

## 2.6.3 Immunité CEM

Le VLT<sup>®</sup> Midi Drive FC 280 est conforme aux exigences relatives aux environnements industriels plus strictes que celles relatives aux environnements résidentiels et commerciaux. Par conséquent, le FC 280 est aussi conforme aux exigences moindres des environnements résidentiels et commerciaux avec une marge de sécurité importante.

Pour prouver l'immunité aux transitoires en salves issus de phénomènes électriques, les essais suivants d'immunité ont été réalisés sur un système composé de :

- un variateur de fréquence (avec les options nécessaires) ;

- un câble de commande blindé ;

- un boîtier de commande avec potentiomètre, câble de moteur et moteur.

<span id="page-43"></span>

Les essais ont été effectués selon les normes de base suivantes :

- **EN 61000-4-2 (CEI 61000-4-2) Décharges électrostatiques (DES) :** simulation de l'influence des décharges électrostatiques générées par le corps humain.

- **EN 61000-4-3 (CEI 61000-4-3) Immunité aux champs rayonnés :** simulation avec modulation d'amplitude de l'influence des radars, matériels de radiodiffusion et appareils de communication mobiles.

- **EN 61000-4-4 (CEI 61000-4-4) Transitoires en salves :** simulation d'interférences provoquées par la commutation d'un contacteur, d'un relais ou de dispositifs analogues.

- **EN 61000-4-5 (CEI 61000-4-5) Surtensions :** simulation de transitoires provoquées, par exemple, par la foudre frappant à proximité d'installations.

- **EN 61000-4-6 (CEI 61000-4-6) Immunité aux champs conduits :** simulation de l'influence d'équipement de transmission connecté par des câbles de raccordement.

Le FC 280 est conforme à la norme CEI 61800-3. Voir le Tableau 2.15 pour des précisions.

|**Plage de tension : 380-480**|**V**|||||
|---|---|---|---|---|---|
|**Norme produit**|||**61800-**|**3**||
|**Test**|**Décharge**<br>**électrostatique**|**Immunité**<br>**aux champs**<br>**rayonnés**|**Salves**|**Surtension**|**Immunité**<br>**aux champs**<br>**conduits**|
|**Critère d'acceptation**|**B**|**B**|**B**|**A**|**A**|
|Câble secteur|–|–|2 kV CN|2 kV/2ΩDM<br>2 kV/12ΩCM|10 VRMS|
|Câble du moteur|–|–|4 kV CCC|–|10 VRMS|
|Câble de la résistance de<br>freinage|–|–|4 kV CCC|–|10 VRMS|
|Câble de répartition de la<br>charge|–|–|4 kV CCC|–|10 VRMS|
|Câble de relais|–|–|4 kV CCC|–|10 VRMS|
|Câble de commande|–|–|Longueur > 2 m<br>(6,6 pi)<br>1 kV CCC|Non blindé :<br>1 kV/42ΩCM|10 VRMS|
|Câble de bus de terrain/<br>standard|–|–|Longueur > 2 m<br>(6,6 pi)<br>1 kV CCC|Non blindé :<br>1 kV/42ΩCM|10 VRMS|
|Câble LCP|–|–|Longueur > 2 m<br>(6,6 pi)<br>1 kV CCC|–|10 VRMS|
|Boîtier|4 kV CD<br>|10 V/m|–|–|–|
||8 kV AD|||||
|**Définitions**||||||
|CD : décharge de contact<br>AD : Rejet d'air||DM : Mode différ<br>CM : Mode comm|fentiel<br>un|CN : injection directe par co<br>CCC : injection par pince de|uplage réseau<br>couplage capacitif|

**Tableau 2.15 Immunité CEM**

<span id="page-44"></span>
