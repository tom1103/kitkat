# 9.2 Spécifications générales

## Alimentation secteur(L1,L2,L3)Tension d'alimentation

200-240 V ±10 %,380-480 V ±10 %,525-690 V ±10 %

## Tension secteur faible/chute de tension secteur :

En cas de tension secteur basse ou de chute de la tension secteur, le variateur FC continue de fonctionner jusqu'à ce que la tension présente sur le circuit intermédiaire descende sous le seuil d'arrêt minimum, qui correspond généralement à moins de 15 % de la tension nominale d'alimentation secteur du variateur de fréquence. Mise sous tension et couple complet ne sont pas envisageables à une tension secteur inférieure à 10 % de la tension nominale d'alimentation secteur du variateur de fréquence.

Fréquence d'alimentation 50/60 Hz ±5 % Écart temporaire max. entrephases secteur 3,0 % de la tension nominale d'alimentation Facteur depuissance réelle()≥ 0,9 à charge nominale Facteur depuissance de déphasage(cos) proche de l'unité(> 0,98)Commutation sur l'entrée d'alimentation L1,L2,L3(hausses depuissance)≤ type deprotection A maximum 2 fois/min Commutation sur l'entrée d'alimentation L1,L2,L3(hausses depuissance)≥ type deprotection B,C maximum 1 fois/min Commutation sur l'entrée d'alimentation L1, L2, L3 (hausses de puissance) ≥ type de protection D, E,F maximum 1 fois/2 min Environnement conforme à la norme EN 60664-1 catégorie de surtension III/degré depollution 2

L'utilisation de l'unité convient sur un circuit limité à 100 000 ampères symétriques (rms), 480/600 V maximum.

|Puissance du moteur(U,V,W)||
|---|---|
|Tension de sortie|0 à 100 % de la tension d'alimentation|
|Fréquence de sortie|0-590 Hz<sup>*</sup>|
|Commutation sur la sortie|Illimitée|
|Temps de rampe|1-3600 s|

* Dépendant de la puissance.

Caractéristiques de couple

Couple de démarrage(couple constant)maximum 110 %pendant 1 min<sup>*</sup> Couple de démarrage maximum 135 %pendant 0,5 s maximum<sup>*</sup> Surcouple(couple constant)maximum 110 %pendant 1 min<sup>*</sup>

*Le pourcentage se réfère au couple nominal du variateur de fréquence.

Longueurs et sections de câble

Longueur max. du câble moteur,blindé/armé VLT<sup>®</sup> HVAC Drive : 150 m Longueur max. du câble moteur,non blindé/non armé VLT<sup>®</sup> HVAC Drive : 300 m Section max. des câbles moteur,secteur,répartition de la charge et freinage * Section max. des bornes de commande,fil rigide 1,5 mm<sup>2</sup> /16 AWG(2 x 0,75 mm<sup>2</sup>)Section max. des bornes de commande,fil souple 1 mm<sup>2</sup> /18 AWG Section max. des bornes de commande,fil avec noyau blindé 0,5 mm<sup>2</sup> /20 AWG Section minimale des bornes de commande 0,25 mm<sup>2</sup>

* Voir les tableaux Alimentation secteur pour plus d'informations !

<span id="page-178"></span>

|**Spécifications générales et...**|**Manuel de configuration**|
|---|---|
|Entrées digitales||
|Entrées digitalesprogrammables|4(6)|
|N° de borne|18,19,27<sup>1)</sup>,29<sup>1)</sup>,32,33,|
|Logique|PNP ou NPN|
|Niveau de tension|0-24 V CC|
|Niveau de tension,"0" logique PNP|<5 V CC|
|Niveau de tension,"1" logique PNP|>10 V CC|
|Niveau de tension,"0" logique NPN|>19 V CC|
|Niveau de tension,"1" logique NPN|<14 V CC|
|Tension maximale sur l'entrée|28 V CC|
|Résistance d'entrée,Ri|env. 4 kΩ|
|Toutes les entrées digitales sont isolées g<br>1) Les bornes 27 et 29 peuvent aussi être|alvaniquement de la tension d'alimentation (PELV) et d'autres bornes haute tension.<br>programmées comme sorties.|
|Entrées analogiques||
|Nombre d'entrées analogiques|2|
|N° de borne|53,54|
|Modes|Tension ou courant|
|Sélection du mode|Commutateurs S201 et S202|
|Mode tension|Commutateur S201/commutateur S202 = Inactif(U)|
|Niveau de tension|0 à +10 V(échelonnable)|
|Résistance d'entrée,Ri|env. 10 kΩ|
|Tension max.|±20 V|
|Mode courant|Commutateur S201/commutateur S202 = Actif(I)|
|Niveau de courant|0/4 à 20 mA(échelonnable)|
|Résistance d'entrée,Ri|env. 200Ω|
|Courant max.|30 mA|
|Résolution des entrées analogiques|10 bits(signe +)|
|Précision des entrées analogiques|Erreur max. 0,5 % de l'échelle totale|
|Largeur de bande|200 Hz|

Les entrées analogiques sont isolées galvaniquement de la tension d'alimentation (PELV) et d'autres bornes haute tension.

![](../_img/p0178-03.png){width=302px}

**Illustration 9.1 Isolation PELV des entrées analogiques**

<span id="page-179"></span>

## Spécifications générales et... Manuel de configuration

|Entrées impulsions||
|---|---|
|Entrées impulsionsprogrammables|2|
|Nombre de bornes impulsion|29,33|
|Fréquence max. à la borne 29,33|110 kHz(activationpush-pull)|
|Fréquence max. à la borne 29,33|5 kHz(collecteur ouvert)|
|Fréquence min. à la borne 29,33|4 Hz|
|Niveau de tension|Voirchapitre 9.2.1|
|Tension maximale sur l'entrée|28 V CC|
|Résistance d'entrée,Ri|env. 4 kΩ|
|Précision d'entrée d'impulsion(0,1-1 kHz)|Erreur max. : 0,1 % de l'échelle totale|
|Sortie analogique||
|Nombre de sorties analogiquesprogrammables|1|
|N° de borne|42|
|Plage de courant de la sortie analogique|0/4-20 mA|
|Résistance max. à la masse de la sortie analogique|500Ω|
|Précision de la sortie analogique|Erreur max. : 0,8 % de l'échelle totale|
|Résolution de la sortie analogique|8 bits|
|La sortie analogique est isolée galvaniquement de la tension d'alimenta<br>Carte de commande,communication série RS-485|tion (PELV) et d'autres bornes haute tension.|
|N° de borne|68(P,TX+,RX+),69(N,TX-,RX-)|
|Borne n° 61|Commun des bornes 68 et 69|
|Le circuit de communication série RS-485 est séparé des autres circuits e<br>(PELV).|t isolé galvaniquement de la tension d'alimentation|

|Sortie digitale||
|---|---|
|Sorties digitales/impulsionsprogrammables|2|
|N° de borne|27,29<sup>1)</sup>|
|Niveau de tension à la sortie digitale/en fréquence|0-24 V|
|Courant de sortie max.(récepteur ou source)|40 mA|
|Charge max. à la sortie en fréquence|1 kΩ|
|Charge capacitive max. à la sortie en fréquence|10 nF|
|Fréquence de sortie min. à la sortie en fréquence|0 Hz|
|Fréquence de sortie max. à la sortie en fréquence|32 kHz|
|Précision de la sortie en fréquence|Erreur max. : 0,1 % de l'échelle totale|
|Résolution des sorties en fréquence|12 bits|

1) Les bornes 27 et 29 peuvent être programmées comme entrée.

La sortie digitale est isolée galvaniquement de la tension d'alimentation (PELV) et d'autres bornes haute tension.

|Carte de commande,sortie 24 V CC :||
|---|---|
|N° de borne|12,13|
|Charge max.|200 mA|

L'alimentation 24 V CC est isolée galvaniquement de la tension d'alimentation (PELV) tout en ayant le même potentiel que les entrées et sorties analogiques et digitales.

<span id="page-180"></span>

## Spécifications générales et...

## Manuel de configuration

|Sorties relais||
|---|---|
|Sorties relaisprogrammables|2|
|**N° de borne relais 01**|1-3(interruption),1-2(établissement)|
|Charge max. sur les bornes(CA-1)<sup>1)</sup>sur 1-3(NF),1-2(NO) (charge résistive)|240 V CA,2 A|
|Charge max. sur les bornes(CA-15)<sup>1)</sup> (charge inductive à cosφ0,4)|240 V CA,0,2 A|
|Charge max. sur les bornes(CC-1)<sup>1)</sup>sur 1-2(NO),1-3(NF) (charge résistive)|60 V CC,1 A|
|Charge max. sur les bornes(CC-13)<sup>1)</sup> (charge inductive)|24 V CC,0,1 A|
|**N° de borne relais 02**|4-6(interruption),4-5(établissement)|
|Charge max. sur les bornes(CA-1)<sup>1)</sup>sur 4-5(NO) (charge résistive)<sup>2)3)</sup>|400 V CA,2 A|
|Charge max. sur les bornes(CA-15)<sup>1)</sup>sur 4-5(NO) (charge inductive à cosφ0,4)|240 V CA,0,2 A|
|Charge max. sur les bornes(CC-1)<sup>1)</sup>sur 4-5(NO) (charge résistive)|80 V CC,2 A|
|Charge max. sur les bornes(CC-13)<sup>1)</sup>sur 4-5(NO) (charge inductive)|24 V CC,0,1 A|
|Charge max. sur les bornes(CA-1)<sup>1)</sup>sur 4-6(NF) (charge résistive)|240 V CA,2 A|
|Charge max. sur les bornes(CA-15)<sup>1)</sup>sur 4-6(NF) (charge inductive à cosφ0,4)|240 V CA,0,2 A|
|Charge max. sur les bornes(CC-1)<sup>1)</sup>sur 4-6(NF) (charge résistive)|50 V CC,2 A|
|Charge max. sur les bornes(CC-13)<sup>1)</sup>sur 4-6(NF) (charge inductive)|24 V CC,0,1 A|
|Charge min. sur les bornes 1-3(NF),1-2(NO),4-6(NF),4-5(NO)|24 V CC 10 mA,24 V CA 20 mA|
|Environnement conforme à la norme EN 60664-1<br>catég|orie de surtension III/degré depollution 2|

## 1) CEI 60947 parties 4 et 5

Les contacts de relais sont isolés galvaniquement du reste du circuit par une isolation renforcée (PELV).

- 2) Catégorie de surtension II

- 3) Applications UL 300 V CA, 2 A

|Carte de commande,sortie 10 V CC|
|---|
|N° de borne<br>50|
|Tension de sortie<br>10,5 V±0,5 V|
|Charge max.<br>25 mA|
|L'alimentation 10 V CC est isolée galvaniquement de la tension d'alimentation (PELV) et d'autres bornes haute tension.|
|Caractéristiques de contrôle|
|Résolution de fréquence de sortie à 0-590 Hz<br>±0,003 Hz|
|Temps de réponse système(bornes 18,19,27,29,32,33)<br>≤2 ms|
|Plage de commande de vitesse(boucle ouverte)<br>1:100 de la vitesse synchrone|
|Précision de vitesse(boucle ouverte)<br>30-4000 tr/min : erreur max.±8 tr/min|

Toutes les caractéristiques de contrôle sont basées sur un moteur asynchrone 4 pôles.

<span id="page-181"></span>

|Environnement|
|---|
|Protection de type A<br>IP20/Châssis,kit IP21/Type 1,IP55/Type 12,IP66/Type 12|
|Protection de type B1/B2<br>IP21/Type 1,IP55/Type 12,IP66/12|
|Protections de types B3/B4<br>IP20/Châssis|
|Protections de types C1/C2<br>IP21/Type 1,IP55/Type 12,IP66/12|
|Protections de types C3/C4<br>IP20/Châssis|
|Kits deprotection disponibles<br>IP21/NEMA 1/IP4Xsur haut de laprotection|
|Essai de vibrationprotection A,B,C<br>1,0g|
|Humidité relative<br>5 %-95 %(CEI 721-3-3) ;classe 3K3(non condensante) pendant le fonctionnement|
|Environnement agressif(CEI 60068-2-43)test H2S<br>classe Kd|
|Méthode d'essai conforme à CEI 60068-2-43 H2S(10jours)|
|Température ambiante(en mode de commutation 60 AVM)|
|- avec déclassement<br>max. 55°C<sup>1)</sup>|
|- avecpuissance de sortie totale des moteurs IE2 typiques(jusqu'à 90 % du courant de sortie)<br>max. 50°C<sup>1)</sup>|
|- avec courant de sortie FC continu max.<br>max. 45°C<sup>1)</sup>|
|1) Pour plus d'informations sur le déclassement, voir le chapitre chapitre 9.6 Exigences particulières.|
|Température ambiante min. enpleine exploitation<br>0 °C|
|Température ambiante min. en exploitation réduite<br>- 10 °C|
|Température durant le stockage/transport<br>-25 - +65/70 °C|
|Altitude max. au-dessus du niveau de la mer sans déclassement<br>1 000 m|
|Altitude max. au-dessus du niveau de la mer avec déclassement<br>3 000 m|
|Déclassement à haute altitude, voir le chapitre chapitre 9.6 Exigences particulières.|
|Normes CEM,Émission<br>EN 61800-3,EN 61000-6-3/4,EN 55011,CEI 61800-3|
|EN 61800-3, EN 61000-6-1/2,|
|Normes CEM,Immunité<br>EN 61000-4-2,EN 61000-4-3,EN 61000-4-4,EN 61000-4-5,EN 61000-4-6|
|Voir le chapitre chapitre 9.6 Exigences particulières.|
|Performance de la carte de commande|
|Intervalle de balayage<br>5 ms|
|Carte de commande,communication série USB|
|Norme USB<br>1.1(Full speed)|
|Fiche USB<br>Fiche "appareil" USB de type B|

**ATTENTION**

**La connexion au PC est réalisée via un câble USB standard hôte/dispositif.**

**La connexion USB est isolée de façon galvanique de la tension d'alimentation (PELV) et d'autres bornes sous haute tension.**

**La connexion USBn'estpasisolée de façon galvanique de la mise à la terre de protection. Utiliser uniquement un ordinateur portable ou de bureau isolé en tant que connexion au connecteur USB sur le ou un câble/convertisseur USB isolé.**

<span id="page-182"></span>

## Protection et caractéristiques

- Protection du moteur thermique électronique contre les surcharges

- La surveillance de la température du radiateur assure l'arrêt du variateur de fréquence lorsque la température atteint 95 °C ± 5 °C. Le reset d'une surtempérature n'est possible que lorsque la température du radiateur est inférieure à 70 °C ± 5 °C (remarque : ces températures peuvent varier en fonction de la puissance, des protections, etc.). Le dispose d'une fonction d'auto-déclassement pour éviter que son radiateur n'atteigne 95 °C.

- Le variateur de fréquence est protégé contre les courts-circuits sur les bornes U, V, W du moteur.

- En cas d'absence de l'une des phases secteur, le variateur s'arrête ou émet un avertissement (en fonction de la charge).

- La surveillance de la tension du circuit intermédiaire assure l'arrêt du variateur de fréquence en cas de tension trop faible ou trop élevée.

- Le variateur de fréquence est protégé contre les défauts de mise à la terre sur les bornes U, V, W du moteur.

## Calcul du rendement du variateur de fréquence

![](../_img/p0182-11.png){width=307px}

**Illustration 9.2 Courbes de rendement typique**

Exemple : prenons comme hypothèse un variateur de fréquence 22 kW, 380-480 V CA avec une charge de 25 %, à 50 % de sa vitesse. Le graphique montre 0,97 ; le rendement nominal pour le FC 22 kW est 0,98. Le rendement réel est donc : 0,97 x 0,98 = 0,95.
