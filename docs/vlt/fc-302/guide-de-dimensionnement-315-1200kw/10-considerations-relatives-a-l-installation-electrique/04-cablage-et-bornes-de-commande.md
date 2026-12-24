# 10.4 Câblage et bornes de commande

Les câbles de commande doivent être blindés et le blindage doit être relié aux deux extrémités de l'armoire métallique de l'unité à l'aide d'un étrier de serrage.

Pour une mise à la terre correcte des câbles de commande, voir Illustration 10.7.

|**Borne**|**Fonction**|
|---|---|
|100, 101|Alimentation auxiliaire S, T|
|102, 103|Alimentation interne S, T|

**Tableau 10.6 Alimentation externe**

## 10.3.7 Connexion à un ordinateur personnel

Pour contrôler le variateur à partir d'un PC, installer le logiciel de programmation MCT 10. Le PC est connecté via un câble USB standard (hôte/dispositif) ou via l'interface RS485, comme illustré à la section Raccordement du bus du guide de programmation.

L'USB est un bus série universel utilisant quatre fils blindés dont la broche 4 (terre) est reliée au blindage du port USB du PC. Tous les PC standard sont fabriqués sans isolation galvanique au niveau du port USB.

Pour éviter d'endommager le contrôleur hôte USB à travers le blindage du câble USB, suivre les recommandations relatives à la mise à la terre formulées dans le manuel d'utilisation.

Lors de la connexion du PC au variateur par un câble USB, Danfoss recommande d'utiliser un isolateur USB avec isolation galvanique pour protéger le contrôleur hôte USB du PC contre les différences de potentiel à la terre. Il est également déconseillé d'utiliser un câble de puissance PC avec une fiche de terre lorsque le PC est connecté au variateur via un câble USB. Ces recommandations permettent de réduire la différence de potentiel à la terre, mais pas de supprimer toutes les différences liées à la connexion de la terre et du blindage au port USB du PC.

<span id="page-166"></span>

### Considérations relatives à ...

![](../_img/p0166-02.png){width=379px}

- 3 Si le potentiel de la terre entre le variateur et le PLC est différent, du bruit électrique peut se produire et nuire à l'ensemble du système. Installer un câble d'égalisation à côté du câble de commande. Section min. du câble : 16 mm² (6 AWG).

- 4 En présence de câbles de commande longs, des boucles de mise à la terre de 50/60 Hz sont possibles. Relier l'une des extrémités du blindage à la terre via un condensateur 100 nF (fils courts).

- 5 Lorsque des câbles de communication série sont utilisés, éliminer les courants de bruit à basse fréquence entre les deux variateurs en connectant une extrémité du blindage à la borne 61. Cette borne est reliée à la terre via une liaison RC interne. Utiliser une paire torsadée afin de réduire l'interférence mode différentiel entre les conducteurs.

**Illustration 10.7 Exemples de mise à la terre**

## 10.4.1 Passage des câbles de commande

Fixer et acheminer tous les fils de commande comme indiqué sur l'Illustration 10.8 et l'Illustration 10.9. Ne pas oublier de raccorder correctement les blindages pour assurer une immunité électrique optimale.

- Isoler le câblage de commande des câbles haute puissance.

- Si le variateur est raccordé à une thermistance, s'assurer que le câblage de commande de la thermistance est blindé et renforcé/doublement isolé. Une tension d'alimentation de 24 V CC est recommandée.

### Connexion du bus de terrain

Les connexions sont faites aux options concernées de la carte de commande. Voir les instructions pertinentes concernant le bus de terrain. Le câble doit être fixé et acheminé avec les autres fils de commande dans l'unité. Voir l'Illustration 10.8 et le Illustration 10.9.

![](../_img/p0166-11.png){width=313px}

<span id="page-167"></span>

![](../_img/p0167-03.png){width=343px}

![](../_img/p0167-04.png){width=273px}

**Illustration 10.8 Passage des câbles de la carte de commande pour les boîtiers E1 et E2**

1 Support de câbles pour l'acheminement des câbles de commande dans les boîtiers F1-F13

**Illustration 10.9 Passage des câbles de la carte de commande pour F1/F3. Câblage de la carte de commande pour F2/F4 et F8-F13, utiliser le même passage.**

Dans les variateurs du boîtier E, il est possible de connecter le bus de terrain depuis le haut de l'unité comme indiqué sur les illustrations suivantes. Sur l'unité IP21/54 (NEMA 1/NEMA 12), une plaque de finition doit être enlevée.

Le numéro du kit pour la connexion du bus de terrain par le haut est 176F1742.

<span id="page-168"></span>

![](../_img/p0168-03.png){width=8px}

![](../_img/p0168-04.png){width=252px}

**Illustration 10.10 Connexion par le haut du réseau de terrain**

![](../_img/p0168-06.png){width=313px}

**Illustration 10.12 Numéros des bornes situés sur les connecteurs**

## 10.4.2 Bornes de commande

L’Illustration 10.11 présente les connecteurs de variateur amovibles. Les fonctions des bornes et leurs réglages par défaut sont résumés du Tableau 10.7 au Tableau 10.9.

![](../_img/p0168-10.png){width=279px}

**Illustration 10.11 Emplacement des bornes de commande**

![](../_img/p0168-12.png){width=8px}

|**Borne**|**Paramètre**|**Réglage**<br>**par défaut**|**Description**|
|---|---|---|---|
|61|–|–|Filtre RC intégré pour<br>la connexion du<br>blindage de câble en<br>cas de problèmes de<br>CEM.|
|68 (+)|Groupe de<br>paramètres 8-3*<br>Réglage Port FC|–|Interface RS485. Un<br>commutateur (BUS<br>TER.) est prévu sur la|
|69 (-)|Groupe de<br>paramètres 8-3*<br>Réglage Port FC|–|carte de commande<br>pour la résistance de<br>terminaison du bus.|

**Tableau 10.7 Descriptions des bornes de communication série**

|**Borne**|**Paramètre**|**Réglage**<br>**par défaut**|**Description**|
|---|---|---|---|
|12, 13|–|+24 V CC|Tension d’alimen-<br>tation 24 V CC des<br>entrées digitales et<br>des transformateurs<br>externes. Le courant<br>de sortie maximal est<br>de 200 mA pour<br>toutes les charges de<br>24 V.|
|18|Paramétre 5-10<br>E.digit.born.18|[8]<br>Démarrage|Entrées digitales.|
|19|Paramétre 5-11<br>E.digit.born.19|[10]<br>Inversion||
|32|Paramétre 5-14<br>E.digit.born.32|[0] Inactif||
|33|Paramétre 5-15<br>E.digit.born.33|[0] Inactif||

<span id="page-169"></span>

|**Borne**|**Paramètre**|**Réglage**<br>**par défaut**|**Description**|
|---|---|---|---|
|27|Paramétre 5-12<br>E.digit.born.27|[2] Lâchage|Pour entrée ou sortie<br>digitale. Le réglage|
|29|Paramétre 5-13<br>E.digit.born.29|[14] Jogging|par défaut est Entrée.|
|20|–|–|Borne commune pour<br>les entrées digitales<br>et potentiel de 0 V<br>pour l’alimentation<br>24 V.|
|37|–|STO|Lorsque la fonction-<br>nalité STO en option<br>n’est pas utilisée, un<br>cavalier est nécessaire<br>entre la borne 12 (ou<br>13) et la borne 37.<br>Cela permet au<br>variateur de<br>fonctionner avec les<br>valeurs de program-<br>mation par défaut.|

**Tableau 10.8 Descriptions des bornes d’entrée/sortie digitale**

|**Borne**|**Paramètre**|**Réglage**<br>**par défaut**|**Description**|
|---|---|---|---|
|39|–|–|Commune à la sortie<br>analogique.|
|42|Paramétre 6-50<br>S.born.42|[0] Inactif|Sortie analogique<br>programmable. 0-20<br>mA ou 4-20 mA à un<br>maximum de 500Ω.|
|50|–|+10 V CC|Tension d’alimen-<br>tation analogique de<br>10 V CC pour un<br>potentiomètre ou une<br>thermistance. 15 mA<br>maximum.|
|53|Groupe de<br>paramètres 6-1*<br>Entrée ANA 1|Référence|Entrée analogique.<br>Pour tension ou<br>courant. Sélectionner|
|54|Groupe de<br>paramètres 6-2*<br>Entrée ANA 2|Retour|mA ou V par les<br>commutateurs A53 et<br>A54.|
|55|–|–|Commun des entrées<br>analogiques|

**Tableau 10.9 Descriptions des bornes d’entrée/sortie analogique**

![](../_img/p0169-07.png){width=307px}

**Illustration 10.13 Bornes des relais 1 et 2**

- Relais 1 et 2. L’emplacement dépend de la configuration du variateur. Se reporter au manuel d’utilisation.

- Bornes sur un équipement intégré en option. Voir les instructions fournies avec l’équipement optionnel.

|**Borne**|**Paramètre**|**Réglage**<br>**par défaut**|**Description**|
|---|---|---|---|
|01, 02, 03|Paramétre 5-40<br>Fonction relais<br>[0]|[0] Inactif|Sortie relais RT. Pour<br>tension CA ou CC et<br>des charges résistives|
|04, 05, 06|Paramétre 5-40<br>Fonction relais<br>[1]|[0] Inactif|ou inductives.|

**Tableau 10.10 Descriptions des bornes de relais**

## 10.4.3 Polarité d'entrée des câbles de commande

![](../_img/p0169-14.png){width=305px}

**Illustration 10.14 Polarité d'entrée des bornes de commande (source PNP)**

<span id="page-170"></span>

![](../_img/p0170-03.png){width=305px}

**Illustration 10.15 Polarité d'entrée des bornes de commande (radiateur NPN)**

**AVIS!**

**Utiliser des câbles blindés pour se conformer aux spécifications d'émissions CEM. Pour plus d'informations, voir chapitre 10.16 Installation selon critères CEM.**

![](../_img/p0170-07.png){width=308px}

**Illustration 10.16 Terminaison du blindage et serre-câble pour câble de commande**

<span id="page-171"></span>

## 10.4.4 Bornes de commande à 12 impulsions

![](../_img/p0171-03.png){width=7px}

![](../_img/p0171-04.png){width=642px}

**10 10**

**Illustration 10.17 Bornes de commande à 12 impulsions**

<span id="page-172"></span>

## 10.4.5 Bornes de commande NAMUR

![](../_img/p0172-05.png){width=328px}

**Illustration 10.18 Bornes de commande NAMUR**

<span id="page-173"></span>
