# 10.10 Courant de fuite

Respecter les réglementations locales et nationales concernant la protection par mise à la terre de l'équipement en cas de courant de fuite supérieur à 3,5 mA. La technologie du variateur implique une commutation haute fréquence à haute puissance. Cette commutation haute fréquence génère un courant de fuite dans la mise à la terre.

Le courant de fuite à la terre provient de plusieurs sources et dépend des différentes configurations du système, notamment :

- filtrage RFI ;

- longueur de câble du moteur ;

- blindage du câble moteur ;

- alimentation du variateur.

Leakage current

![](../_img/p0183-21.png){width=6px}

![](../_img/p0183-22.png){width=8px}

Motor cable length

**Illustration 10.22 Influence de la longueur de câble du moteur et du dimensionnement puissance sur le courant de fuite. Puissance a > puissance b.**

Le courant de fuite dépend également de la distorsion de la ligne.

Un défaut de mise à la terre peut introduire un courant CC dans le courant de fuite. Si des relais RCD sont utilisés, les réglementations locales doivent être respectées. Les relais doivent convenir à la protection d'équipements triphasés avec pont redresseur et décharge courte lors de la mise sous tension. Voir le chapitre 10.10 Courant de fuite pour plus de détails.

<span id="page-184"></span>

![](../_img/p0184-03.png){width=305px}

**Illustration 10.23 Influence de la distorsion de la ligne sur le courant de fuite**

Si le courant de fuite dépasse 3,5 mA, le respect de la norme EN/CEI 61800-5-1 (norme produit concernant les entraînements électriques de puissance) exige une attention particulière.

Renforcer la mise à la terre avec les exigences suivantes en matière de protection par mise à la terre :

- Fil de mise à la terre (borne 95) d'au moins 10 mm² (8 AWG) de section.

- Deux fils de terre séparés respectant les consignes de dimensionnement.

Voir les normes EN/CEI 61800-5-1 et EN 50178 pour plus d'informations.

### Utilisation de RCD

Lorsque des relais de protection différentielle (RCD), aussi appelés disjoncteurs de fuite à la terre (ELCB), sont utilisés, respecter les éléments suivants :

- Utiliser les RCD de type B capables de détecter les courants CA et CC.

- Utiliser des RCD avec un retard pour éviter les pannes dues aux courants à la terre transitoires.

- Dimensionner les RCD selon la configuration du système et en tenant compte de l'environnement d'installation.

Le courant de fuite comprend plusieurs fréquences provenant de la fréquence secteur et de la fréquence de commutation. La détection de la fréquence de commutation dépend du type de RCD utilisé.

![](../_img/p0184-16.png){width=308px}

*Illustration 10.24 Sources principales du courant de fuite*

**Illustration 10.25 Influence de la fréquence de coupure des RCD sur le courant de fuite**
