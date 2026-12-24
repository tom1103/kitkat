# 2.8 Courant de fuite à la terre

Suivre les réglementations locales et nationales concernant la mise à la terre de protection de l'équipement en cas de courant de fuite > 3,5 mA.

La technologie du variateur de fréquence implique une commutation de fréquence élevée à des puissances importantes. Cela génère un courant de fuite dans la mise à la terre. Un courant de défaut dans le variateur de fréquence au niveau du bornier de puissance de sortie peut contenir une composante CC pouvant charger les condensateurs du filtre et entraîner un courant à la terre transitoire.

Le courant de fuite à la terre provient de plusieurs sources et dépend des différentes configurations du système dont le filtrage RFI, les câbles du moteur blindés et la puissance du variateur de fréquence.

![](../_img/p0044-20.png){width=308px}

**Illustration 2.29 Influence de la longueur de câble et de la puissance sur le courant de fuite, Pa>Pb**

<span id="page-45"></span>

![](../_img/p0045-03.png){width=642px}

*Illustration 2.31 Sources secteur du courant de fuite*

*Illustration 2.30 Influence de la distorsion de la ligne sur le*

Le courant de fuite dépend également de la distorsion de la ligne.

**AVIS!**

**Un courant de fuite élevé peut entraîne l'extinction des RCD. Pour éviter ce problème, ôter la vis RFI quand un filtre est en cours de chargement.**

La norme EN/CEI 61800-5-1 (norme produit concernant les systèmes d'entraînement électriques) exige une attention particulière si le courant de fuite dépasse 3,5 mA. La mise à la terre doit être renforcée de l'une des façons suivantes :

**Illustration 2.32 Influence de la fréquence de coupure du RCD sur la réponse/mesure**

- Fil de terre (borne 95) d'au moins 10 mm<sup>2</sup> (8 AWG).

- Deux fils de terre séparés respectant les consignes de dimensionnement.

Pour plus de détails, voir la Note applicative sur les RCD.
