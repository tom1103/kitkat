# 10.4 Câblage et bornes de commande

- Utiliser des étriers de serrage pour relier le blindage à la plaque arrière conductrice du variateur et à l'armoire métallique de la résistance de freinage.

Les câbles de commande doivent être blindés et le blindage doit être relié aux deux extrémités de l'armoire métallique de l'unité à l'aide d'un étrier de serrage.

- Dimensionner la section du câble de la résistance de freinage en fonction du couple de freinage.

Pour une mise à la terre correcte des câbles de commande, voir Illustration 10.4.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Borne</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>81, 82</td><td>Bornes de résistance de freinage</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Borne</strong></th><th><strong>Paramètre</strong></th><th><strong>Réglage par défaut</strong></th><th><strong>Description</strong></th></tr>
<tr><td>61</td><td>–</td><td>–</td><td>Filtre RC intégré pour la connexion du blindage de câble en cas de problèmes de CEM.</td></tr>
<tr><td>68 (+)</td><td>Groupe de paramètres 8-3* Réglage Port FC</td><td>–</td><td rowspan="2">Interface RS485. Un commutateur (BUS TER.) est prévu sur la carte de commande pour la résistance de terminaison du bus.</td></tr>
<tr><td>69 (-)</td><td>Groupe de paramètres 8-3* Réglage Port FC</td><td>–</td></tr>
</table>
</div>

**Tableau 10.5 Descriptions des bornes de communication série**

<span id="page-154"></span>

|**Borne**|**Paramètre**|**Réglage**<br>**par défaut**|**Description**|**Borne**|**Paramètre**|**Réglage**<br>**par défaut**||**Description**|
|---|---|---|---|---|---|---|---|---|
|12, 13|–|+24 V CC|Tension d’alimen-<br>tation 24 V CC des<br>entrées digitales et<br>des transformateurs<br>externes. Le courant<br>de sortie maximal est<br>de 200 mA pour<br>toutes les charges de<br>24 V.|53<br>54<br>55|Groupe de<br>paramètres 6-1*<br>Entrée ANA 1<br>Groupe de<br>paramètres 6-2*<br>Entrée ANA 2<br>–|Référence<br>Retour|–|Entrée analogique.<br>Pour tension ou<br>courant. Sélectionner<br>mA ou V par les<br>commutateurs A53 et<br>A54.<br>Commun des entrées<br>analogiques|

**Tableau 10.7 Descriptions des bornes d’entrée/sortie analogique**

|18|Paramétre 5-10<br>E.digit.born.18|[8]<br>Démarrage|Entrées digitales.||||
|---|---|---|---|---|---|---|
|19|Paramétre 5-11|[10]||**Bornes des relais**|||
|32|E.digit.born.19<br>Paramétre 5-14<br>E.digit.born.32|[0] Inactif<br>Inversion||RELAY 1|RELAY 2|130BF156 10|
|33|Paramétre 5-15<br>E.digit.born.33|[0] Inactif||01    02    03<br>**Illustration 10.8 Bornes des relais 1 et 2**|04    05    06||
|27|Paramétre 5-12<br>E.digit.born.27|[2] Lâchage Pour entrée ou sortie|digitale. Le réglage||||
|29|Paramétre 5-13|[14] Jogging|par défaut est Entrée.||||

- Relais 1 et 2. L’emplacement dépend de la configuration du variateur. Se reporter au manuel d’utilisation.

||E.digit.born.29|||
|---|---|---|---|
|20|–|–|Borne commune pour<br>les entrées digitales|

- Bornes sur un équipement intégré en option. Voir les instructions fournies avec l’équipement optionnel.

||||et potentiel de 0 V<br>pour l’alimentation<br>24 V.|||||
|---|---|---|---|---|---|---|---|
|37|–|STO|Lorsque la fonction-<br>nalité STO en option<br>n’est pas utilisée, un<br>cavalier est nécessaire<br>entre la borne 12 (ou<br>13) et la borne 37.<br>Cela permet au<br>variateur de<br>fonctionner avec les<br>valeurs de program-<br>mation par défaut.|**Borne**<br>01, 02, 03<br>04, 05, 06<br>**Tableau 10.8 Descriptions des bornes de relais**|**Paramètre**<br>Paramétre 5-40<br>Fonction relais<br>[0]<br>Paramétre 5-40<br>Fonction relais<br>[1]|**Réglage**<br>**par défaut**<br>[0] Inactif<br>[0] Inactif|**Description**<br>Sortie relais RT. Pour<br>tension CA ou CC et<br>des charges résistives<br>ou inductives.|

![](../_img/p0154-05.png){width=305px}

**Tableau 10.6 Descriptions des bornes d’entrée/sortie digitale**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Borne</strong></th><th><strong>Paramètre</strong></th><th><strong>Réglage par défaut</strong></th><th><strong>Description</strong></th></tr>
<tr><td>39</td><td>–</td><td>–</td><td>Commune à la sortie analogique.</td></tr>
<tr><td>42</td><td>Paramétre 6-50 S.born.42</td><td>[0] Inactif</td><td>Sortie analogique programmable. 0-20 mA ou 4-20 mA à un maximum de 500 Ω.</td></tr>
<tr><td>50</td><td>–</td><td>+10 V CC</td><td>Tension d’alimen-tation analogique de 10 V CC pour un potentiomètre ou une thermistance. 15 mA maximum.</td></tr>
</table>
</div>

<span id="page-155"></span>
