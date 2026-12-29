# 10.4 Câblage et bornes de commande

Les câbles de commande doivent être blindés et le blindage doit être relié aux deux extrémités de l'armoire métallique de l'unité à l'aide d'un étrier de serrage. Pour une mise à la terre correcte des câbles de commande, voir Illustration 10.4.

![](../_img/p0163-05.png){width=289px}

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1</td><td>Les câbles de commande et de communication série doivent être installés à l'aide d'étriers de serrage aux deux extrémités aﬁn d'assurer le meilleur contact électrique possible.</td></tr>
<tr><td>2</td><td>Ne pas utiliser des extrémités de câble torsadées (queues de cochon), car elles augmentent l'impédance du blindage aux fréquences élevées.</td></tr>
<tr><td>3</td><td>Si le potentiel de la terre entre le variateur et le PLC est diﬀérent, du bruit électrique peut se produire et nuire à l'ensemble du système. Installer un câble d'égalisation à côté du câble de commande. Section min. du câble :<br>16 mm² (6 AWG).</td></tr>
<tr><td>4</td><td>En présence de câbles de commande longs, des boucles de mise à la terre de 50/60 Hz sont possibles. Relier l'une des extrémités du blindage à la terre via un condensateur 100 nF (ﬁls courts).</td></tr>
<tr><td>5</td><td>Lorsque des câbles de communication série sont utilisés, éliminer les courants de bruit à basse fréquence entre les deux variateurs en connectant une extrémité du blindage à la borne 61. Cette borne est reliée à la terre via une liaison RC interne. Utiliser une paire torsadée aﬁn de réduire l'interférence mode diﬀérentiel entre les conducteurs.</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Borne</strong></th><th><strong>Paramètre</strong></th><th><strong>Réglage par défaut</strong></th><th><strong>Description</strong></th></tr>
<tr><td>61</td><td>–</td><td>–</td><td>Filtre RC intégré pour la connexion du blindage de câble en cas de problèmes de CEM.</td></tr>
<tr><td>68 (+)</td><td>Groupe de paramètres 8-3* Réglage Port FC</td><td>–</td><td rowspan="2">Interface RS485. Un commutateur (BUS TER.) est prévu sur la carte de commande pour la résistance de terminaison du bus.</td></tr>
<tr><td>69 (-)</td><td>Groupe de paramètres 8-3* Réglage Port FC</td><td>–</td></tr>
</table>
</div>

**Tableau 10.5 Descriptions des bornes de communication série**

<span id="page-165"></span>

### Manuel de configuration

|**Borne**|**Paramètre**|**Réglage**<br>**par défaut**|**Description**|**Borne**||**Paramètre**||**Réglage**<br>**par défaut**||**Description**||
|---|---|---|---|---|---|---|---|---|---|---|---|
|12, 13|–|+24 V CC|Tension d’alimen-<br>tation 24 V CC des<br>entrées digitales et<br>des transformateurs<br>externes. Le courant<br>de sortie maximal est<br>de 200 mA pour<br>toutes les charges de<br>24 V.|39<br>42<br>50||–<br>Paramétre 6-50<br>Terminal 42<br>Output<br>–||[0] Inactif<br>+10 V CC|–|Commune à la sortie<br>analogique.<br>Sortie analogique<br>programmable.<br>0-20 mA ou<br>4-20 mA à un<br>maximum de 500 Ω .<br>Tension d’alimen-<br>tation analogique de||
|18|Paramétre 5-10<br>Terminal 18<br>Digital Input|[8]<br>Démarrage|Entrées digitales.|||||||10 V CC pour un<br>potentiomètre ou une<br>thermistance. 15 mA||
|19|Paramétre 5-11<br>Terminal 19<br>Digital Input|[10]<br>Inversion||53||Groupe de<br>paramètres 6-1*||Référence||maximum.<br>Entrée analogique.<br>Pour tension ou||
|32|Paramétre 5-14<br>Terminal 32<br>Digital Input|[0] Inactif||54||Entrée ANA 1<br>Groupe de<br>paramètres 6-2*||Retour||courant. Sélectionner<br>mA ou V par les<br>commutateurs A53 et||
|33|Paramétre 5-15<br>Terminal 33<br>Digital Input|[0] Inactif||55||Entrée ANA 2<br>–|||–|A54.<br>Commun des entrées<br>analogiques||
|27|Paramétre 5-12<br>Terminal 27<br>Digital Input|[2] Lâchage Pour entrée ou sortie|digitale. Le réglage<br>par défaut est Entrée.|**Tableau 10.7 Descriptions des bornes d’entrée/sortie**<br>**analogique**||||||||
|29|Paramétre 5-13<br>Terminal 29|[14] Jogging||**Bornes des relais**||||||||
|20|Digital Input<br>–|–|les entrées digitales<br>Borne commune pour<br>et potentiel de 0 V<br>pour l’alimentation<br>24 V.|RELAY 1<br>01    02    03<br>**Illustration 10.8 Bornes des relais 1 et 2**|||RELAY 2<br>04    05    06||||130BF156 10|
|37|–|STO|Lorsque la fonction-<br>nalité STO en option<br>n’est pas utilisée, un<br>cavalier est nécessaire<br>entre la borne 12 (ou|**•**|Relais 1 et 2. L’emplacement dépend de la<br>conﬁguration du variateur. Se reporter au manuel<br>d’utilisation .|||||||

- Bornes sur un équipement intégré en option. Voir les instructions fournies avec l’équipement optionnel.

|13) et la borne 37.<br>Cela permet au<br>variateur de<br>fonctionner avec les<br>valeurs de program-<br>mation par défaut.|**Borne**|**Paramètre**|**Réglage**<br>**par défaut**|**Description**|
|---|---|---|---|---|

![](../_img/p0165-04.png){width=294px}

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Borne</strong></th><th><strong>Paramètre</strong></th><th><strong>Réglage par défaut</strong></th><th><strong>Description</strong></th></tr>
<tr><td>01, 02, 03</td><td>Paramétre 5-40 Function Relay [0]</td><td>[0] Inactif</td><td rowspan="2">Sortie relais RT. Pour tension CA ou CC et des charges résistives ou inductives.</td></tr>
<tr><td>04, 05, 06</td><td>Paramétre 5-40 Function Relay [1]</td><td>[0] Inactif</td></tr>
</table>
</div>

**Tableau 10.6 Descriptions des bornes d’entrée/sortie digitale**

**Tableau 10.8 Descriptions des bornes de relais**

<span id="page-166"></span>
