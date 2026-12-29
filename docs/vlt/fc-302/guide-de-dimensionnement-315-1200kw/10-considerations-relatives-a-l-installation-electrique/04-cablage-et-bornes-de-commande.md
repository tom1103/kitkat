# 10.4 Câblage et bornes de commande

Les câbles de commande doivent être blindés et le blindage doit être relié aux deux extrémités de l'armoire métallique de l'unité à l'aide d'un étrier de serrage.

Pour une mise à la terre correcte des câbles de commande, voir Illustration 10.7.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Borne</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>100, 101</td><td>Alimentation auxiliaire S, T</td></tr>
<tr><td>102, 103</td><td>Alimentation interne S, T</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Borne</strong></th><th><strong>Paramètre</strong></th><th><strong>Réglage par défaut</strong></th><th><strong>Description</strong></th></tr>
<tr><td>61</td><td>–</td><td>–</td><td>Filtre RC intégré pour la connexion du blindage de câble en cas de problèmes de CEM.</td></tr>
<tr><td>68 (+)</td><td>Groupe de paramètres 8-3* Réglage Port FC</td><td>–</td><td rowspan="2">Interface RS485. Un commutateur (BUS TER.) est prévu sur la carte de commande pour la résistance de terminaison du bus.</td></tr>
<tr><td>69 (-)</td><td>Groupe de paramètres 8-3* Réglage Port FC</td><td>–</td></tr>
</table>
</div>

**Tableau 10.7 Descriptions des bornes de communication série**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Borne</strong></th><th><strong>Paramètre</strong></th><th><strong>Réglage par défaut</strong></th><th><strong>Description</strong></th></tr>
<tr><td>12, 13</td><td>–</td><td>+24 V CC</td><td>Tension d’alimen-tation 24 V CC des entrées digitales et des transformateurs externes. Le courant de sortie maximal est de 200 mA pour toutes les charges de 24 V.</td></tr>
<tr><td>18</td><td>Paramétre 5-10 E.digit.born.18</td><td>[8] Démarrage</td><td rowspan="4">Entrées digitales.</td></tr>
<tr><td>19</td><td>Paramétre 5-11 E.digit.born.19</td><td>[10] Inversion</td></tr>
<tr><td>32</td><td>Paramétre 5-14 E.digit.born.32</td><td>[0] Inactif</td></tr>
<tr><td>33</td><td>Paramétre 5-15 E.digit.born.33</td><td>[0] Inactif</td></tr>
</table>
</div>

<span id="page-169"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Borne</strong></th><th><strong>Paramètre</strong></th><th><strong>Réglage par défaut</strong></th><th><strong>Description</strong></th></tr>
<tr><td>27</td><td>Paramétre 5-12 E.digit.born.27</td><td>[2] Lâchage</td><td rowspan="2">Pour entrée ou sortie digitale. Le réglage par défaut est Entrée.</td></tr>
<tr><td>29</td><td>Paramétre 5-13 E.digit.born.29</td><td>[14] Jogging</td></tr>
<tr><td>20</td><td>–</td><td>–</td><td>Borne commune pour les entrées digitales et potentiel de 0 V pour l’alimentation 24 V.</td></tr>
<tr><td>37</td><td>–</td><td>STO</td><td>Lorsque la fonction-nalité STO en option n’est pas utilisée, un cavalier est nécessaire entre la borne 12 (ou 13) et la borne 37. Cela permet au variateur de fonctionner avec les valeurs de program-mation par défaut.</td></tr>
</table>
</div>

**Tableau 10.8 Descriptions des bornes d’entrée/sortie digitale**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Borne</strong></th><th><strong>Paramètre</strong></th><th><strong>Réglage par défaut</strong></th><th><strong>Description</strong></th></tr>
<tr><td>39</td><td>–</td><td>–</td><td>Commune à la sortie analogique.</td></tr>
<tr><td>42</td><td>Paramétre 6-50 S.born.42</td><td>[0] Inactif</td><td>Sortie analogique programmable. 0-20 mA ou 4-20 mA à un maximum de 500 Ω.</td></tr>
<tr><td>50</td><td>–</td><td>+10 V CC</td><td>Tension d’alimen-tation analogique de 10 V CC pour un potentiomètre ou une thermistance. 15 mA maximum.</td></tr>
<tr><td>53</td><td>Groupe de paramètres 6-1* Entrée ANA 1</td><td>Référence</td><td rowspan="2">Entrée analogique. Pour tension ou courant. Sélectionner mA ou V par les commutateurs A53 et A54.</td></tr>
<tr><td>54</td><td>Groupe de paramètres 6-2* Entrée ANA 2</td><td>Retour</td></tr>
<tr><td>55</td><td>–</td><td>–</td><td>Commun des entrées analogiques</td></tr>
</table>
</div>

**Tableau 10.9 Descriptions des bornes d’entrée/sortie analogique**

![](../_img/p0169-07.png){width=307px}

**Illustration 10.13 Bornes des relais 1 et 2**

- Relais 1 et 2. L’emplacement dépend de la configuration du variateur. Se reporter au manuel d’utilisation.

- Bornes sur un équipement intégré en option. Voir les instructions fournies avec l’équipement optionnel.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Borne</strong></th><th><strong>Paramètre</strong></th><th><strong>Réglage par défaut</strong></th><th><strong>Description</strong></th></tr>
<tr><td>01, 02, 03</td><td>Paramétre 5-40 Fonction relais [0]</td><td>[0] Inactif</td><td rowspan="2">Sortie relais RT. Pour tension CA ou CC et des charges résistives ou inductives.</td></tr>
<tr><td>04, 05, 06</td><td>Paramétre 5-40 Fonction relais [1]</td><td>[0] Inactif</td></tr>
</table>
</div>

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
