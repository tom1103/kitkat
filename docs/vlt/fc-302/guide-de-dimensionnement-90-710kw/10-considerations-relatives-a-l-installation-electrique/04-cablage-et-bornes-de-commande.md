# 10.4 Câblage et bornes de commande

- Utiliser des étriers de serrage pour relier le blindage à la plaque arrière conductrice du variateur et à l'armoire métallique de la résistance de freinage.

Les câbles de commande doivent être blindés et le blindage doit être relié aux deux extrémités de l'armoire métallique de l'unité à l'aide d'un étrier de serrage.

- Dimensionner la section du câble de la résistance de freinage en fonction du couple de freinage.

Pour une mise à la terre correcte des câbles de commande, voir Illustration 10.4.

|**Borne**|**Fonction**|
|---|---|
|81, 82|Bornes de résistance de freinage|

**Tableau 10.4 Bornes de résistance de freinage**

<span id="page-152"></span>

![](../_img/p0152-02.png){width=379px}

- 3 Si le potentiel de la terre entre le variateur et le PLC est différent, du bruit électrique peut se produire et nuire à l'ensemble du système. Installer un câble d'égalisation à côté du câble de commande. Section min. du câble : 16 mm² (6 AWG).

- 4 En présence de câbles de commande longs, des boucles de mise à la terre de 50/60 Hz sont possibles. Relier l'une des extrémités du blindage à la terre via un condensateur 100 nF (fils courts).

- 5 Lorsque des câbles de communication série sont utilisés, éliminer les courants de bruit à basse fréquence entre les deux variateurs en connectant une extrémité du blindage à la borne 61. Cette borne est reliée à la terre via une liaison RC interne. Utiliser une paire torsadée afin de réduire l'interférence mode différentiel entre les conducteurs.

**Illustration 10.4 Exemples de mise à la terre**

## 10.4.1 Passage des câbles de commande

Fixer et acheminer tous les fils de commande comme indiqué sur l'Illustration 10.5. Ne pas oublier de raccorder correctement les blindages pour assurer une immunité électrique optimale.

- Isoler le câblage de commande des câbles haute puissance.

- Si le variateur est raccordé à une thermistance, s'assurer que le câblage de commande de la thermistance est blindé et renforcé/doublement isolé. Une tension d'alimentation de 24 V CC est recommandée.

### Connexion du bus de terrain

Les connexions sont faites aux options concernées de la carte de commande. Voir les instructions pertinentes concernant le bus de terrain. Le câble doit être fixé et acheminé avec les autres fils de commande dans l'unité. Voir l'Illustration 10.5.

![](../_img/p0152-11.png){width=313px}

<span id="page-153"></span>

![](../_img/p0153-02.png){width=294px}

![](../_img/p0153-03.png){width=8px}

**Illustration 10.5 Passage des câbles de la carte de commande pour E1h. Passage identique pour les boîtiers E2h et D1h-D8h.**

![](../_img/p0153-05.png){width=280px}

![](../_img/p0153-06.png){width=8px}

**Illustration 10.6 Emplacement des bornes de commande**

![](../_img/p0153-08.png){width=313px}

**Illustration 10.7 Numéros des bornes situés sur les connecteurs**

## 10.4.2 Bornes de commande

L’Illustration 10.6 présente les connecteurs de variateur amovibles. Les fonctions des bornes et leurs réglages par défaut sont résumés du Tableau 10.5 au Tableau 10.7.

|**Borne**|**Paramètre**|**Réglage**<br>**par défaut**|**Description**|
|---|---|---|---|
|61|–|–|Filtre RC intégré pour<br>la connexion du<br>blindage de câble en<br>cas de problèmes de<br>CEM.|
|68 (+)|Groupe de<br>paramètres 8-3*<br>Réglage Port FC|–|Interface RS485. Un<br>commutateur (BUS<br>TER.) est prévu sur la|
|69 (-)|Groupe de<br>paramètres 8-3*<br>Réglage Port FC|–|carte de commande<br>pour la résistance de<br>terminaison du bus.|

**Tableau 10.5 Descriptions des bornes de communication série**

<span id="page-154"></span>

|**Borne**|**Paramètre**|**Réglage**<br>**par défaut**|**Description**|**Borne**|**Paramètre**|**Réglage**<br>**par défaut**|**Description**|
|---|---|---|---|---|---|---|---|
|12, 13|–|+24 V CC|Tension d’alimen-<br>tation 24 V CC des<br>entrées digitales et|53|Groupe de<br>paramètres 6-1*<br>Entrée ANA 1|Référence|Entrée analogique.<br>Pour tension ou<br>courant. Sélectionner|
||||des transformateurs<br>externes. Le courant<br>de sortie maximal est|54|Groupe de<br>paramètres 6-2*<br>Entrée ANA 2|Retour|mA ou V par les<br>commutateurs A53 et<br>A54.|
||||de 200 mA pour<br>toutes les charges de|55|–|–|Commun des entrées<br>analogiques|
||||24 V.|||||
|18|Paramétre 5-10<br>E.digit.born.18|[8]<br>Démarrage|Entrées digitales.|**Tableau 1**|**0.7 Descriptions d**|**es bornes d’**|**entrée/sortie analogiq**|
|19|Paramétre 5-11|[10]||**Bornes des**|**relais**|||
||E.digit.born.19|Inversion||||||
|32|Paramétre 5-14<br>E.digit.born.32|[0] Inactif||RELAY 1|RELAY 2|||
|33|Paramétre 5-15|[0] Inactif||01    02    0|3<br>04    05    0|6||
||E.digit.born.33|||**Illtti**|**108 B d**|**li 1 t 2**||
|27|Paramétre 5-12<br>E.digit.born.27|[2] Lâchage|Pour entrée ou sortie<br>digitale. Le réglage|**usrao**|**. ornes es**|**reas  e**||
|29|Paramétre 5-13<br>|[14] Jogging|par défaut est Entrée.|**•**<br>R|elais 1 et 2. L’em|placement|dépend de la|
||E.digit.born.29|||ci|nfiguration du|i  variateur Se|i    reporter aumanue|
|20|–|–|Borne commune pour<br>les entrées digitales<br>et potentiel de 0 V<br>pour l’alimentation<br>24 V.|i<br>d’<br>**•**<br>B<br>le<br>o|i<br>utilisation.<br>ornes sur un éq<br>s instructions fo<br>ptionnel.|i  .<br>uipement in<br>urnies avec|i<br>tégré en option. Voi<br>l’équipement|
|37|–|STO|Lorsque la fonction-<br>nalité STO en option<br>’|**Borne**|**Paramètre**|**Réglage**<br>**par défaut**|**Description**|
||||nest pas utilisée, un<br>cavalier est nécessaire<br>entre la borne 12 (ou<br>|01, 02, 03|Paramétre 5-40<br>Fonction relais<br>[0]|[0] Inactif|Sortie relais RT. Pour<br>tension CA ou CC et<br>des charges résistives|
||||13) et la borne 37.<br>Cela permet au<br>variateur de|04, 05, 06|Paramétre 5-40<br>Fonction relais|[0] Inactif|<br>ou inductives.|
||||<br>fonctionner avec les||[1]|||
||||valeurs de program-<br>mation par défaut.|**Tableau 1**|**0.8 Descriptions d**|**es bornes de**|**relais**|

**Tableau 10.7 Descriptions des bornes d’entrée/sortie analogique**

![](../_img/p0154-05.png){width=305px}

- Relais 1 et 2. L’emplacement dépend de la configuration du variateur. Se reporter au manuel d’utilisation.

- Bornes sur un équipement intégré en option. Voir les instructions fournies avec l’équipement optionnel.

**Tableau 10.6 Descriptions des bornes d’entrée/sortie digitale**

|**Borne**|**Paramètre**|**Réglage**<br>**par défaut**|**Description**|
|---|---|---|---|
|39|–|–|Commune à la sortie<br>analogique.|
|42|Paramétre 6-50<br>S.born.42|[0] Inactif|Sortie analogique<br>programmable. 0-20<br>mA ou 4-20 mA à un<br>maximum de 500Ω.|
|50|–|+10 V CC|Tension d’alimen-<br>tation analogique de<br>10 V CC pour un<br>potentiomètre ou une<br>thermistance. 15 mA<br>maximum.|

<span id="page-155"></span>
