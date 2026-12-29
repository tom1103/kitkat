# 9.5 Protection du courant de fuite à la terre

Suivre les réglementations locales et nationales concernant la mise à la terre de protection de l'équipement en cas de courant de fuite > 3,5 mA.

Le raccordement de protection par mise à la terre doit présenter une section minimale de 10 mm<sup>2</sup> ou 2 fils séparés avec chacun la même section que les fils de phase. La technologie du variateur de fréquence implique une commutation de fréquence élevée à des puissances importantes. Cela génère un courant de fuite dans la mise à la terre.

Le courant de fuite à la terre provient de plusieurs sources et dépend des différentes configurations du système dont le filtrage RFI, une longueur de câble moteur, les câbles moteur blindés et la puissance du variateur de fréquence.

![](../_img/p0138-06.png){width=291px}

**Illustration 9.37 Influence de la longueur de câble moteur et de la puissance sur le courant de fuite. Puissance a > Puissance b**

Le courant de fuite dépend également de la distorsion de la ligne.

![](../_img/p0138-09.png){width=211px}

La norme EN/CEI 61800-5-1 (norme produit concernant les systèmes d'entraînement électriques) exige une attention particulière si le courant de fuite dépasse 3,5 mA. La mise à la terre doit être renforcée de l'une des façons suivantes :

- Fil de terre (borne 95) d'au moins 10 mm<sup>2</sup>

- Deux fils de terre séparés respectant les consignes de dimensionnement

Voir les normes EN/CEI 61800-5-1 et EN 50178 pour plus d'informations.

### Utilisation de RCD

Lorsque des relais de protection différentielle (RCD), aussi appelés disjoncteurs de mise à la terre (ELCB), sont utilisés, respecter les éléments suivants :

- Utiliser des RCD de type B uniquement car ils sont capables de détecter les courants CA et CC.

- Utiliser des RCD avec un retard pour éviter les pannes dues aux courants à la terre transitoires.

- Dimensionner les RCD selon la configuration du système et en tenant compte de l'environnement d'installation.

Le courant de fuite comprend plusieurs fréquences provenant de la fréquence secteur et de la fréquence de commutation. La détection de la fréquence de commutation dépend du type de RCD utilisé.

![](../_img/p0138-20.png){width=308px}

*Illustration 9.39 Sources principales du courant de fuite*

La quantité de courant de fuite détectée par les RCD dépend de la fréquence de coupure des RCD.

**Illustration 9.38 Influence de la distorsion de la ligne sur le courant de fuite**

<span id="page-139"></span>

![](../_img/p0139-02.png){width=83px}

![](../_img/p0139-03.png){width=91px}

![](../_img/p0139-04.png){width=177px}

![](../_img/p0139-05.png){width=186px}

*Illustration 9.41 Sorties de relais 1 et 2*

Pour définir le relais de sortie, voir le groupe de paramètre 5-4* Relais.

![](../_img/p0139-07.png){width=295px}

*Illustration 9.40 Influence de la fréquence de coupure du RCD*

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>No.</strong></td><td>01-02</td><td>Établissement (normalement ouvert)</td></tr>
<tr><td rowspan="3"></td><td>01-03</td><td>Interruption (normalement fermé)</td></tr>
<tr><td>04-05</td><td>Établissement (normalement ouvert)</td></tr>
<tr><td>04-06</td><td>Interruption (normalement fermé)</td></tr>
</table>
</div>

**Tableau 9.18 Description des relais**
