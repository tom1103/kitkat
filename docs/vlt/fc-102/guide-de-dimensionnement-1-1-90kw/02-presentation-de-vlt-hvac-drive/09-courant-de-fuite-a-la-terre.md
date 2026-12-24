# 2.11 Courant de fuite à la terre

Suivre les réglementations locales et nationales concernant la mise à la terre de protection de l'équipement en cas de courant de fuite > 3,5 mA.

La technologie du variateur de fréquence implique une commutation de fréquence élevée à des puissances importantes. Cela génère un courant de fuite dans la mise à la terre. Un courant de défaut dans le variateur de fréquence au niveau du bornier de puissance de sortie peut contenir une composante CC pouvant charger les condensateurs du filtre et entraîner un courant à la terre transitoire.

<span id="page-55"></span>

Le courant de fuite à la terre provient de plusieurs sources et dépend des différentes configurations du système dont le filtrage RFI, les câbles du moteur blindés et la puissance du variateur de fréquence.

![](../_img/p0055-04.png){width=157px}

**Illustration 2.35 Influence de la longueur de câble et de la puissance sur le courant de fuite. Pa > Pb**

![](../_img/p0055-06.png){width=154px}

**Illustration 2.36 Influence de la distorsion de la ligne sur le courant de fuite**

- Utiliser les RCD de type B uniquement car ils sont capables de détecter les courants CA et CC.

- Utiliser des RCD avec un retard du courant d'appel pour éviter les pannes dues aux courants à la terre transitoires.

- Dimensionner les RCD selon la configuration du système et en tenant compte de l'environnement d'installation.

![](../_img/p0055-11.png){width=264px}

*Illustration 2.37 Sources principales du courant de fuite*

![](../_img/p0055-12.png){width=153px}

**Illustration 2.38 Influence de la fréquence de coupure du RCD sur la réponse/mesure**

**AVIS!**

**En cas d'utilisation d'un filtre, désactiver le par. 14-50 Filtre RFI pendant la charge pour éviter qu'un courant de fuite élevé n'entraîne la commutation du RCD.**

La norme EN/CEI 61800-5-1 (norme produit concernant les systèmes d'entraînement électriques) exige une attention particulière si le courant de fuite dépasse 3,5 mA. La mise à la terre doit être renforcée de l'une des façons suivantes :

- Fil de terre (borne 95) d'au moins 10 mm<sup>2</sup>

- Deux fils de terre séparés respectant les consignes de dimensionnement

Voir les normes EN/CEI 61800-5-1 et EN 50178 pour plus d'informations.

## Utilisation de RCD

Lorsque des relais de protection différentielle (RCD), aussi appelés disjoncteurs de mise à la terre (ELCB), sont utilisés, respecter les éléments suivants.

Voir également la Note applicative du RCD, MN90G.
