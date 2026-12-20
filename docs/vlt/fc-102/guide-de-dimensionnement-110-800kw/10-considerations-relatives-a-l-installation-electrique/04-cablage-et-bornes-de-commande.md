# 10.4 Câblage et bornes de commande

Les câbles de commande doivent être blindés et le blindage doit être relié aux deux extrémités de l'armoire métallique de l'unité à l'aide d'un étrier de serrage. Pour une mise à la terre correcte des câbles de commande, voir Illustration 10.4.

![](../_img/p0163-05.png){width=289px}

|1|Les câbles de commande et de communication série<br>doivent être installés à l'aide d'étriers de serrage aux deux<br>extrémités afin d'assurer le meilleur contact électrique<br>possible.|
|---|---|
|2|Ne pas utiliser des extrémités de câble torsadées (queues<br>de cochon), car elles augmentent l'impédance du blindage<br>aux fréquences élevées.|
|3|Si le potentiel de la terre entre le variateur et le PLC est<br>différent, du bruit électrique peut se produire et nuire à<br>l'ensemble du système. Installer un câble d'égalisation à<br>côté du câble de commande. Section min. du câble :<br>16 mm² (6 AWG).|
|4|En présence de câbles de commande longs, des boucles<br>de mise à la terre de 50/60 Hz sont possibles. Relier l'une<br>des extrémités du blindage à la terre via un condensateur<br>100 nF (fils courts).|
|5|Lorsque des câbles de communication série sont utilisés,<br>éliminer les courants de bruit à basse fréquence entre les<br>deux variateurs en connectant une extrémité du blindage<br>à la borne 61. Cette borne est reliée à la terre via une<br>liaison RC interne. Utiliser une paire torsadée afin de<br>réduire l'interférence mode différentiel entre les<br>conducteurs.|

**Illustration 10.4 Exemples de mise à la terre**

## 10.4.1 Passage des câbles de commande

Fixer et acheminer tous les fils de commande comme indiqué sur l'Illustration 10.5. Ne pas oublier de raccorder correctement les blindages pour assurer une immunité électrique optimale.

- Isoler le câblage de commande des câbles haute puissance.

- Si le variateur est raccordé à une thermistance, s'assurer que le câblage de commande de la thermistance est blindé et renforcé/doublement isolé. Une tension d'alimentation de 24 V CC est recommandée.

<span id="page-164"></span>

### Connexion du bus de terrain

Les connexions sont faites aux options concernées de la carte de commande. Voir les instructions pertinentes concernant le bus de terrain. Le câble doit être fixé et acheminé avec les autres fils de commande dans l'unité. Voir l'Illustration 10.5.

![](../_img/p0164-05.png){width=294px}

![](../_img/p0164-06.png){width=8px}

**Illustration 10.5 Passage des câbles de la carte de commande pour E1h. Passage identique pour les boîtiers E2h et D1h-D8h.**

## 10.4.2 Bornes de commande

L’Illustration 10.6 présente les connecteurs de variateur amovibles. Les fonctions des bornes et leurs réglages par défaut sont résumés du Tableau 10.5 au Tableau 10.7.

![](../_img/p0164-10.png){width=280px}

![](../_img/p0164-11.png){width=8px}

**Illustration 10.6 Emplacement des bornes de commande**

![](../_img/p0164-13.png){width=313px}

**Illustration 10.7 Numéros des bornes situés sur les connecteurs**

|**Borne**|**Paramètre**|**Réglage**<br>**par défaut**|**Description**|
|---|---|---|---|
|61|–|–|Filtre RC intégré pour<br>la connexion du<br>blindage de câble en<br>cas de problèmes de<br>CEM.|
|68 (+)|Groupe de<br>paramètres 8-3*<br>Réglage Port FC|–|Interface RS485. Un<br>commutateur (BUS<br>TER.) est prévu sur la|
|69 (-)|Groupe de<br>paramètres 8-3*<br>Réglage Port FC|–|carte de commande<br>pour la résistance de<br>terminaison du bus.|

**Tableau 10.5 Descriptions des bornes de communication série**

<span id="page-165"></span>

### Manuel de configuration

|**Borne**|**Paramètre**|**Réglage**<br>**par défaut**|**Description**|**Borne**<br>**Paramètre**|**Réglage**<br>**par défaut**|**Description**|
|---|---|---|---|---|---|---|
|12, 13|–|+24 V CC|Tension d’alimen-<br>tation 24 V CC des|39<br>–|–|Commune à la sortie<br>analogique.|
||||entrées digitales et<br>des transformateurs<br>externes. Le courant<br>de sortie maximal est<br>de 200 mA pour|42<br>Paramétre 6-50<br>Terminal 42<br>Output|[0] Inactif|Sortie analogique<br>programmable.<br>0-20 mA ou<br>4-20 mA à un<br>maximum de 500Ω.|
||||toutes les charges de<br>24 V.|50<br>–|+10 V CC|Tension d’alimen-<br>tation analogique de|
|18|Paramétre 5-10<br>Terminal 18<br>Digital Input|[8]<br>Démarrage|Entrées digitales.|||10 V CC pour un<br>potentiomètre ou une<br>thermistance. 15 mA|
|19|Paramétre 5-11|[10]||||maximum.|
||Terminal 19<br>Digital Input|Inversion||53<br>Groupe de<br>paramètres 6-1*|Référence|Entrée analogique.<br>Pour tension ou|
|32|Paramétre 5-14|[0] Inactif||Entrée ANA 1||courant. Sélectionner|
||Terminal 32<br>Digital Input|||54<br>Groupe de<br>paramètres 6-2*|Retour|mA ou V par les<br>commutateurs A53 et|
|33|Paramétre 5-15|[0] Inactif||Entrée ANA 2||A54.|
||Terminal 33|||55<br>–|–|Commun des entrées|
||Digital Input|||||analogiques|
|27|Paramétre 5-12<br>Terminal 27<br>Digital Input|[2] Lâchage|Pour entrée ou sortie<br>digitale. Le réglage<br>par défaut est Entrée.|**Tableau 10.7 Descriptions d**<br>**analogique**|**es bornes d’**|**entrée/sortie**|
|29|Paramétre 5-13<br>Terminal 29|[14] Jogging||**Bornes des relais**||0|
||Digital Input|||||561|
|20|–|–|Borne commune pour<br>les entrées digitales<br>et potentiel de 0 V|RELAY 1<br>RELAY 2<br>01    02    03<br>04    05    0|6|130BF1|
||||pour l’alimentation<br>24 V.|**Illustration 10.8 Bornes des**|**relais 1 et 2**||
|37|–|STO|Lorsque la fonction-<br>nalité STO en option<br>n’est pas utilisée, un<br>cavalier est nécessaire<br>entre la borne 12 (ou|**•**<br>Relais 1 et 2. L’em<br>configuration du<br>d’utilisation.|placement<br>i  variateur. Se|dépend de la<br>i    reporter aumanuel|
||||<br>13) et la borne 37.<br>Cela permet au<br>variateur de|**•**<br>Bornes sur un éq<br>les instructions fo<br>optionnel.|uipement in<br>urnies avec|tégré en option. Voir<br>l’équipement|
||||fonctionner avec les||||
||||valeurs de program-<br>mation par défaut.|**Borne**<br>**Paramètre**|**Réglage**<br>**par défaut**|**Description**|

![](../_img/p0165-04.png){width=294px}

- Bornes sur un équipement intégré en option. Voir les instructions fournies avec l’équipement optionnel.

|**Borne**|**Paramètre**|**Réglage**<br>**par défaut**|**Description**|
|---|---|---|---|
|01, 02, 03|Paramétre 5-40<br>Function Relay<br>[0]|[0] Inactif|Sortie relais RT. Pour<br>tension CA ou CC et<br>des charges résistives|
|04, 05, 06|Paramétre 5-40<br>Function Relay<br>[1]|[0] Inactif|ou inductives.|

**Tableau 10.6 Descriptions des bornes d’entrée/sortie digitale**

**Tableau 10.8 Descriptions des bornes de relais**

<span id="page-166"></span>
