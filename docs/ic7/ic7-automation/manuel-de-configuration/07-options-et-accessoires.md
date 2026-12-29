# 7 Options et accessoires

## 7.1 Vue d’ensemble des options et accessoires

La série iC7 comprend également plusieurs options et accessoires, notamment :

- Extensions fonctionnelles

- Panneaux de commande

- Options de communication

- Filtres

En cas de commande séparée, les options livrées comprennent un guide imprimé comprenant les consignes de sécurité et d’installation de base.

## 7.2 Options de communication

Les options de communication pour les variateurs iC7 sont divisées entre des protocoles de bus de terrain utilisés pour commander les appareils, et des protocoles de surveillance pour fournir des données à SCADA ou au cloud, par exemple.

Le variateur est équipé d’un protocole Modbus TCP de série. Les protocoles de bus de terrain suivants sont disponibles :

- PROFINET RT OS7PR

- EtherNet/IP OS7IP

- EtherCAT OS7EC

De plus, le protocole de surveillance OPC UA peut être ajouté en tant que bus secondaire aux protocoles de bus de terrain Ethernet standard. Tous les protocoles de communication sont disponibles en tant que sélections installées en usine ou en tant que mises à niveau sur site avec un jeton de preuve d’achat.

Pour connaître les codes de commande des options de communication, voir <u>12.2.4 Caractéristiques de la carte de commande (+Bxxx).</u>

## 7.3 Options d’extension fonctionnelle

### 7.3.1 Vue d’ensemble

D’autres fonctions d’E/S peuvent être ajoutées aux variateurs de fréquence iC7-Automation pour répondre aux besoins spécifiques des applications. Selon le châssis du variateur de fréquence, il est possible d’ajouter jusqu’à quatre extensions fonctionnelles.

**Tableau 5: Options d’extension fonctionnelle pour variateurs de fréquence iC7-Automation**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Description</strong></th></tr>
<tr><td>General Purpose I/O OC7C0</td><td>L’option General Purpose I/O ajoute trois entrées digitales, deux sorties digitales, deux entrées ana-logiques, une sortie analogique et un dispositif de prise en charge de la mesure de la température (Pt1000, Ni1000 et KTY81).</td></tr>
<tr><td>Relay Option OC7R0</td><td>L’option Relais offre trois relais supplémentaires : 2 NO/NF et 1 NO nominal jusqu’à 250 V CA/2 A.</td></tr>
<tr><td>Encoder/Resolver Option OC7M0</td><td>L’option Encoder/Resolver permet de connecter un ou deux dispositifs comme retour de vitesse/po-sition ou référence. Les types de dispositifs suivants sont pris en charge :<br>• Codeur incrémental (TTL, HTL et SinCos)<br>• Codeur absolu (SSI, HIPERFACE®, HIPERFACE DSL®, EnDat, BiSS C)<br>• Résolveur<br>Les codeurs rotatifs et linéaires sont pris en charge. En outre, une sortie de simulation de codeur TTL peut être utilisée pour dupliquer l’une des entrées de codeur/résolveur ou d’autres signaux de posi-tion.</td></tr>
</table>
</div>

<span id="page-40"></span>

**Tableau 5: Options d’extension fonctionnelle pour variateurs de fréquence iC7-Automation  - (suite)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Temperature Measurement OC7T0</td><td>L’option Temperature Measurement ajoute cinq entrées de capteur de température avec entrée de compensation. Les capteurs pris en charge sont Pt100, Pt1000, Ni1000 et KTY81.</td></tr>
<tr><td>Digital 230 V AC Input OC7D0</td><td>L’option Digital 230 V AC Input ajoute cinq entrées digitales 42-240 V CA isolées galvaniquement.</td></tr>
</table>
</div>

### 7.3.2 Emplacements d’option

Les options se trouvent dans les emplacements A-E. Pour plus d’informations sur les positions physiques détaillées des emplacements d’option, voir <u>Illustration 7.</u>

Étant donné que les connexions à certaines positions d’option sont établies via d’autres options, les dépendances suivantes doivent être respectées lors de la conception du système :

- L’option à l’emplacement B nécessite une option à l’emplacement A.

- L’option à l’emplacement D nécessite une option à l’emplacement C.

- L’option à l’emplacement E nécessite des options à la fois à l’emplacement C et à l’emplacement D.

**CONSEIL :** Lors de la commande de châssis Fx02-Fx05 sans option ou avec une option à l’emplacement A uniquement, il est important de bien réfléchir si plus d’une option est nécessaire ultérieurement. L’ajout d’options supplémentaires augmente la profondeur du variateur de fréquence. Pour garantir l’évolutivité, sélectionner le code +CBX0 lors de la commande d’un variateur de fréquence.

**Tableau 6: Nombre d’extensions fonctionnelles par châssis**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Châssis</strong></th><th><strong>Nombre d’options</strong></th><th><strong>Emplacement d’option</strong></th></tr>
<tr><td>FA02a-FA05a</td><td>1</td><td>A</td></tr>
<tr><td>FA02b</td><td>2</td><td>A, B</td></tr>
<tr><td>FA03b-FA04b</td><td>3</td><td>A, B, C</td></tr>
<tr><td>FA05b</td><td>4</td><td>A, B, C, D</td></tr>
<tr><td>FA06-FA12</td><td rowspan="3">4</td><td rowspan="3">A, C, D, E</td></tr>
<tr><td>FB09-FB12</td></tr>
<tr><td>FK06-FK12</td></tr>
</table>
</div>

<span id="page-41"></span>

![](_img/p0041-01.png){width=682px}

**Illustration 7: Emplacements d’option dans les variateurs de fréquence iC7-Automation**

<span id="page-42"></span>

## 7.4 Filtres et options de freinage

### 7.4.1 Filtres sinus

Des filtres sinus sont installés à la sortie du variateur de fréquence lorsqu’une protection du moteur supplémentaire est nécessaire ou pour réduire le bruit de commutation acoustique du moteur.

Le filtre fournit une sortie sinusoïdale au moteur. Le filtre sinus réduit également les contraintes d’isolation du moteur, et est nécessaire lorsque les conditions de fonctionnement sur les bornes du moteur dépassent les spécifications du moteur. Le bruit acoustique du moteur est également atténué en raison de la forme d’ondes sinusoïdale.

Un kit IP21/UL type 1 est disponible pour faire passer la classe de protection du filtre sinus IP20/UL type ouvert à IP21/UL type 1. Pour plus d’informations sur la sélection et la commande du filtre et des accessoires appropriés, voir <u>12.3.2.1 Directives de sélection.</u>

En cas d’utilisation de filtres sinus à la sortie, il est important de s’assurer que la fréquence de commutation du variateur correspond aux caractéristiques du filtre. Pour les variateurs de fréquence iC7-Automation, cela se fait en configurant les paramètres suivants dans le groupe de paramètres 3.5 Output Filter :

- Dans le paramètre 3.5.1 Output Filter Type, sélectionner Sine-wave Filter.

- Dans le paramètre 3.5.2 Filter Capacitance, régler la capacité en μF.

- Dans le paramètre 3.5.3 Filter Inductance, régler l’inductance en mH.

- Dans le paramètre 3.5.4 Filter Inductance Resistance, régler la résistance en ohm.

Les réglages par défaut des variateurs de fréquence iC7-Automation correspondent aux filtres proposés par Danfoss. Pour plus d’informations sur les caractéristiques pertinentes des filtres, voir 12.3.2.2 <u>Sine-wave Filter OF7S1. Pour plus d’informations sur les</u> paramètres, voir le guide d’application de l’application logicielle utilisée.

Le variateur protège contre les surcharges en réduisant le courant et la fréquence de commutation. Si la fréquence de résonance du filtre est supérieure à celle du filtre Danfoss, il faut s’attendre à un déclassement du courant de sortie du variateur, ce qui nécessite généralement de sélectionner un variateur de taille supérieure. La fréquence de résonance du filtre est calculée comme suit :

La fréquence de commutation minimale doit être au moins trois fois supérieure à la fréquence de résonance.

### 7.4.2 Filtres dU/dt

Les filtres dU/dt sont installés à la sortie du variateur lorsqu’une protection du moteur supplémentaire est nécessaire pour réduire la contrainte de tension dU/dt sur l’isolation du moteur causée par les commutations de tension du variateur.

Comparés aux filtres sinus, les filtres dU/dt ont une fréquence d’arrêt plus élevée et des valeurs d’inductance et de capacité plus basses. Avec un filtre dU/dt, la forme d’onde de tension fournie au moteur est toujours en forme d’impulsion, mais le courant est sinusoïdal.

### 7.4.3 Filtres de mode commun

Les filtres haute fréquence de mode commun (HF-CM) sont utilisés pour réduire les courants en mode commun, généralement pour réduire les courants de palier ou pour réduire les courants haute fréquence qui circulent dans la mise à la terre du système. Les filtres HFCM peuvent être utilisés avec d’autres mesures d’atténuation, telles que des filtres dU/dt et sinus.

Pour plus d’informations sur la sélection des filtres de mode commun haute fréquence, voir <u>12.3.3.1 Directives de sélection. Pour les</u> codes de commande, voir <u>12.3.3.2 Filtres de noyau de mode commun haute fréquence.</u>

Pour les châssis FK09-FK12 et FB09-FB12, des kits de noyaux HF-CM dédiés sont disponibles. Pour les châssis FK09c/FB09c et FK10c/ FB10c, les noyaux peuvent être préinstallés dans les variateurs en usine. Pour connaître les codes de commande des kits, voir 12.4 <u>Commande des options et accessoires.</u>

<span id="page-43"></span>

### 7.4.4 Filtres harmoniques

Les filtres harmoniques réduisent la charge harmonique sur l’alimentation réseau. Des filtres dédiés permettent de réduire la distorsion harmonique totale (THDi) à 5 ou 10 %.

L’Advanced Harmonic Filter OF7P2 est un filtre harmonique passif doté d’un circuit d’absorption réglée à 2 étages. Le circuit d’absorption

est spécialement réglé pour éliminer les harmoniques à partir du 5<sup>e</sup> harmonique, et est spécialement conçu pour la fréquence d’alimentation.

L’Advanced Harmonic Filter est doté d’une protection IP20/UL type ouvert UL compact qui s’intègre facilement dans l’espace existant dans le panneau ou à côté du variateur. Le filtre est conçu pour être monté sur une surface solide. Si le filtre est monté sur un socle ou sur une paroi perforée dans une armoire, une plaque arrière est nécessaire.

Un kit IP21/UL type 1 est également disponible en option pour une meilleure protection.

Pour plus d’informations sur la sélection et la commande du filtre et des accessoires appropriés, voir 12.3.1.1 <u>Directives de sélection des filtres harmoniques.</u>

### 7.4.5 Résistances de freinage

Dans les applications où le moteur est utilisé comme un frein, l’énergie est générée dans le moteur et renvoyée vers le variateur. La tension du circuit CC du variateur augmente lorsque l’énergie ne peut pas être transportée à nouveau vers le moteur. Dans les applications avec freinage fréquent et/ou charges à inertie élevée, cette augmentation peut entraîner une alarme de surtension du variateur, puis un arrêt.

Les résistances de freinage sont utilisées pour dissiper l’énergie excédentaire liée au freinage par récupération. La résistance est sélectionnée en fonction de sa valeur ohmique, de son taux de dissipation de puissance et de sa taille physique. Danfoss propose une gamme complète de différentes résistances spécialement conçues pour les variateurs Danfoss.

### 7.4.6 Freinage au moyen du variateur de fréquence

#### 7.4.6.1 Vue d’ensemble du freinage au moyen du variateur de fréquence

Lors du freinage du moteur et de sa charge connectée, l’énergie est renvoyée au variateur de fréquence. Par conséquent, la tension du bus CC augmente. Il existe trois moyens potentiels permettant au variateur de fréquence de dissiper l’énergie et de maintenir la tension CC dans une plage de fonctionnement :

- Application du freinage CA au moteur : Le variateur de fréquence utilise les pertes dans un moteur (moteur à induction type) et, par surmagnétisation, l’énergie excédentaire est dissipée dans le moteur. L’application du freinage CA au moteur fonctionne généralement avec des moteurs plus petits et moins efficaces, et augmente la performance de freinage lorsque le temps de freinage n’est pas critique et qu’un freinage cyclique n’est pas nécessaire.

- Répartition de la charge : Dans un scénario de répartition de la charge, l’énergie excédentaire est partagée avec d’autres variateurs de fréquence connectés via une connexion CC. La quantité d’énergie qui peut être dissipée dépend de la charge totale du système et de la capacité à utiliser l’énergie excédentaire.

- Freinage par résistance : L’énergie excédentaire est dissipée dans une résistance par un hacheur de freinage dans le variateur de fréquence. La résistance doit correspondre à l’application et au variateur de fréquence pour fournir les performances requises.

La durée et la puissance dissipée pendant la séquence de freinage dépendent des caractéristiques de l’application, par exemple l’inertie, l’abaissement de la charge et le freinage continu.

Un freinage cyclique (jusqu’à 1 minute toutes les 5 ou 10 minutes) est possible dans les limites des caractéristiques de charge autorisées du variateur. En cas de freinage prolongé (>1 minute toutes les 5 ou 10 minutes), la puissance de freinage ne doit pas excéder le dimensionnement puissance du variateur.

Pour plus d’informations sur les limitations de la capacité de freinage, voir 8.2.6 <u>Valeurs nominales du frein 380-500 V CA.</u>

<span id="page-44"></span>

Pour plus d’informations sur le freinage par résistance, voir <u>7.4.6.2 Freinage par résistance.</u>

#### 7.4.6.2 Freinage par résistance

L’énergie excédentaire est dissipée dans une résistance de freinage connectée à la sortie de frein du variateur.

La résistance de freinage doit être dimensionnée pour correspondre à la quantité d’énergie à éliminer de l’application, à la puissance de freinage appliquée et à la tension de freinage du variateur. Les informations suivantes sont nécessaires pour dimensionner correctement la résistance de freinage :

- Puissance de freinage maximale (Ppointe)

- Durée du cycle de freinage (tcycle)

- Période de freinage effective (tfrein)

#### 7.4.6.3 Sélection d’une résistance de freinage

Sélectionner une résistance de freinage en fonction du variateur actuel et de la performance de freinage nécessaire. En cas de sélection d’une résistance adaptée spécifiquement à une certaine application, suivre ces instructions.

**1.** Calculer la valeur ohmique maximale de la résistance de freinage :

Pmoteur doit être saisie en watts. Voir le <u>Tableau 7</u> pour la valeur nominale UCC. Le niveau de tension de frein dépend de la tension d’alimentation et de la sélection de la classe de tension de l’unité. La classe de tension de l’unité est définie dans le paramètre P 2.2.1.1 Classe de tension de l’unité (paramètre numéro 2832).

**Tableau 7: Valeur nominale UCC pour les calculs**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Tension d’alimentation</strong></th><th><strong>Tension réseau dans le code du modèle</strong></th><th><strong>Réglage de la classe de ten-sion de l’unité</strong></th><th><strong>Valeur UCC (V)</strong></th></tr>
<tr><td rowspan="3">380-500 V</td><td rowspan="3">05</td><td>Basse</td><td>705</td></tr>
<tr><td>Moyenne</td><td>770</td></tr>
<tr><td>Haute</td><td>780</td></tr>
</table>
</div>

Mbr(%) est le couple pendant le freinage. Lors du freinage au-dessus du couple nominal (couple de 100 %), la courbe de charge appliquée (LO, HO1 ou HO2) du variateur doit être respectée.

ηFC est le rendement du variateur et ηmoteur est le rendement du moteur.

   - Ü En utilisant Mbr% = 150 %, ηFC = 0,98, ηmoteur = 0,96 pour les variateurs de 380-500 V (code du modèle 05), le calcul peut être simplifié comme suit :

      - ¢ Lorsque la tension de frein est réglée sur Moyenne ou Haute pour un variateur de 380-500 V :

      - ¢ Lorsque la tension de frein est réglée sur Basse pour un variateur de 380-500 V :

**2.** Vérifier que la résistance de freinage se trouve dans la plage admissible pour le variateur. S’assurer que le variateur de fréquence correspond à la puissance de freinage. Si une résistance présentant une valeur ohmique trop élevée est sélectionnée, le variateur de fréquence ne peut pas freiner au niveau de performance requis.

Lors de la sélection d’une résistance de freinage pour une application spécifique, suivre les étapes supplémentaires suivantes :

<span id="page-45"></span>

**3.** Calculer la puissance maximale dissipée dans la résistance :

   **4.** Sélectionner une résistance qui correspond à la puissance maximale et qui peut consommer l’énergie dissipée vers la résistance (dimensionnement puissance continu) dans les conditions d’installation données, en fonction de la courbe de charge de freinage basée sur les valeurs Pcrête, tfrein et tcycle.

- Ü En fonction des calculs, sélectionner la résistance de freinage adaptée aux exigences du système et de l’application.

**Que faire ensuite:** Pour plus d’informations sur le réglage des paramètres de fonctionnement de la résistance de freinage, tels que la résistance, la valeur de puissance et la surveillance thermique, se reporter au guide d’application.

#### 7.4.6.4 Considérations relatives aux performances de freinage

Le variateur de fréquence doit pouvoir freiner à la puissance nominale requise. Voir le Tableau 8 pour plus d’informations sur les valeurs minimale et maximale de la résistance de freinage.

En cas de freinage continu avec les châssis Fx02-Fx08, la puissance nominale du variateur de fréquence ne doit pas être dépassée.

**Tableau 8: Valeurs nominales de la résistance de freinage pour les variateurs 380-500 V**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Code produit</strong><sup>(1)</sup></th><th><strong>Rmin [Ω]</strong></th><th><strong>Rmax [Ω]</strong></th></tr>
<tr><td>05-01A3</td><td>418</td><td>4650</td></tr>
<tr><td>05-01A8</td><td>418</td><td>4650</td></tr>
<tr><td>05-02A4</td><td>408</td><td>4650</td></tr>
<tr><td>05-03A0</td><td>201</td><td>2240</td></tr>
<tr><td>05-04A0</td><td>198</td><td>2240</td></tr>
<tr><td>05-05A6</td><td>98</td><td>1090</td></tr>
<tr><td>05-07A2</td><td>98</td><td>1090</td></tr>
<tr><td>05-09A2</td><td>52</td><td>580</td></tr>
<tr><td>05-12A5</td><td>52</td><td>580</td></tr>
<tr><td>05-16A0</td><td>37</td><td>420</td></tr>
<tr><td>05-24A0</td><td>25</td><td>280</td></tr>
<tr><td>05-31A0</td><td>18</td><td>200</td></tr>
<tr><td>05-38A0</td><td>12,6</td><td>140</td></tr>
<tr><td>05-43A0</td><td>12,6</td><td>140</td></tr>
<tr><td>05-61A0</td><td>8</td><td>89</td></tr>
<tr><td>05-73A0</td><td>8</td><td>89</td></tr>
<tr><td>05-90A0</td><td>5,3</td><td>59</td></tr>
<tr><td>05-106A</td><td>5,3</td><td>59</td></tr>
<tr><td>05-147A</td><td>3,2</td><td>36</td></tr>
<tr><td>05-170A</td><td>3,2</td><td>36</td></tr>
<tr><td>05-206A</td><td>3,6</td><td>36</td></tr>
<tr><td>05-245A</td><td>2,9</td><td>29</td></tr>
<tr><td>05-302A</td><td>2,4</td><td>24</td></tr>
</table>
</div>

<span id="page-46"></span>

**Tableau 8: Valeurs nominales de la résistance de freinage pour les variateurs 380-500 V - (suite)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Code produit</strong><sup>(1)</sup></th><th><strong>Rmin [Ω]</strong></th><th><strong>Rmax [Ω]</strong></th></tr>
<tr><td>05-395A</td><td>2</td><td>20</td></tr>
<tr><td>05-480A</td><td>1,6</td><td>16</td></tr>
<tr><td>05-588A</td><td>1,4</td><td>14</td></tr>
<tr><td>05-658A</td><td>1,5</td><td>15</td></tr>
<tr><td>05-736A</td><td>0,8</td><td>8</td></tr>
<tr><td>05-799A</td><td>0,9</td><td>9</td></tr>
<tr><td>05-893A</td><td>2,0</td><td>20</td></tr>
<tr><td>05-1 000</td><td>0,85</td><td>8,5</td></tr>
<tr><td>05-1 120</td><td>0,9</td><td>9</td></tr>
<tr><td>05-1 260</td><td>0,8</td><td>8</td></tr>
</table>
</div>

_1) Le code produit se compose du code de tension réseau et du code de courant nominal du code du modèle. Pour plus d’informations, voir 12.2.1 Vue d’ensemble._

Les châssis FA02-FA05 sont équipés du hacheur de freinage de série. Pour les autres châssis, le hacheur de freinage est une sélection optionnelle indiquée dans le code du modèle, par exemple **+ACBC** .

#### 7.4.6.5 Considérations relatives à l’installation de la résistance de freinage

- Utiliser un câble blindé pour connecter la résistance de freinage, et maintenir la longueur du câble aussi courte que possible afin de réduire les émissions électromagnétiques. La longueur maximale du câble relié à la résistance de freinage est de 10 m (33 pi).

- Placer la résistance de freinage à un endroit où il est possible de la refroidir. Pour éviter tout risque d’incendie, faire attention aux conditions environnementales et à l’emplacement d’installation, car la résistance de freinage chauffe pendant le fonctionnement. Éviter de disposer des matériaux inflammables à proximité de la résistance de freinage.

- Pour assurer la protection thermique de la résistance de freinage dans des conditions de surcharge, les résistances de freinage intégrant une commutateur thermique peuvent être surveillées par le variateur de fréquence. Pour plus de détails, se reporter au guide d’application.

- Lors de l’installation de la résistance de freinage, respecter les réglementations locales et les consignes de la résistance concernée.

## 7.5 Kits et accessoires

### 7.5.1 Vue d’ensemble des kits et accessoires

Une large sélection de kits, d’accessoires et de pièces de rechange est disponible pour prendre en charge l’installation, la flexibilité de l’agencement, la mise à niveau et le fonctionnement continu des variateurs de fréquence iC7-Automation.

### 7.5.2 Kits de refroidissement par canal arrière

Le refroidissement par canal arrière s’applique aux châssis Fx09-Fx12 et constitue une alternative à la manière traditionnelle de dissiper la chaleur à l’intérieur d’une armoire d’installation électrique ou d’un local électrique, où la chaleur est évacuée par des ventilateurs ou des unités de refroidissement supplémentaires.

Dans le cadre d’un refroidissement par canal arrière, un conduit de canal arrière fait passer de l’air de refroidissement sur les radiateurs, tout en évitant au maximum la zone électronique. Un joint IP54/UL type 12 est présent entre le conduit de refroidissement par canal arrière et la zone électronique du variateur de fréquence iC7-Automation. Le refroidissement par canal arrière permet d’évacuer 90 % des pertes de chaleur directement à l’extérieur de la protection et de réduire considérablement la taille du système de refroidissement dans le panneau ou la salle de commande. Cette conception améliore la fiabilité et prolonge la vie du composant en réduisant considérablement les températures internes de l’armoire et la contamination des composants électroniques.

<span id="page-47"></span>

Différents kits de refroidissement par canal arrière permettent de rediriger le débit d’air en fonction de besoins particuliers. Pour plus d’informations, voir 10.8.8.3 <u>Refroidissement par canal arrière. Pour plus d’informations sur la commande de kits de refroidissement, voir 12.4 Commande des options et accessoires.</u>

### 7.5.3 Kits de socle

Deux variantes de kits de socle en option sont disponibles pour les variateurs de fréquence autonomes FK09-FK12 :

- 200 mm (7,9 po)

- 400 mm (15,8 po)

Un socle et une plaque d’entrée des câbles sont nécessaires pour le bon fonctionnement du variateur. Le socle est doté d’une grille avant qui offre un débit d’air adéquat pour refroidir le variateur.

Les châssis FK10c/FB10c, FK11/FB11 et FK12/FB12 sont livrés avec un socle de 200 mm (7,9 po) de série, car ces variateurs de fréquence sont toujours montés de manière autonome.

Les kits de socle disponibles sont répertoriés au point 12.4 <u>Commande des options et accessoires. Pour plus de détails sur l’installation,</u> se reporter aux guides d’installation des kits.

### 7.5.4 Kits de montage et câbles du panneau de commande

Les panneaux de commande peuvent également être montés à l’écart des variateurs, par exemple sur un mur ou un panneau, ce qui permet une commande et une surveillance à distance des variateurs. La classe de protection des kits de montage est IP55/UL type 21.

Le panneau de commande nécessite un câble dédié. La longueur maximale prise en charge du câble du panneau de commande est de 10 m (33 pi).

Il existe deux types de kits de montage :

- Kit de montage aligné

- Kit de montage panneau sur porte

![](_img/p0047-15.png){width=682px}

**Illustration 8: Panneau de commande monté dans le kit de montage aligné (gauche) et le kit de montage panneau sur porte (droite)**

Les kits de montage et les options de câble disponibles sont répertoriés dans <u>12.4 Commande des options et accessoires. Pour plus</u> d’informations sur l’installation des kits de montage, se reporter au _Guide d’installation des kits de montage du panneau de commande de la série iC7_ .

<span id="page-48"></span>

### 7.5.5 Kits d’installation de câbles et de fils

Des kits d’installation de câbles et de fils supplémentaires sont disponibles pour faciliter le câblage et fournir des points de mise à la terre supplémentaires.

Le kit à fils multiples permet de raccorder trois fils à une seule borne dans les châssis Fx09-Fx10. Le kit comprend des pièces pour réaliser des raccordements à fils multiples à trois bornes réseau et trois bornes du moteur. Le kit de barre de mise à la terre fournit des points de mise à la terre supplémentaires pour les châssis FK09-FK12/FB09-FB12.

Pour plus de détails sur la commande de kits à fils multiples et de barres de mise à la terre, voir <u>12.4 Commande des options et</u>

<u>accessoires.</u>

<span id="page-49"></span>
