# 6.7 Sécurité

## 6.7.1 Essai de haute tension

Effectuer un essai de haute tension en court-circuitant les bornes U, V, W, L1, L2 et L3. Alimenter les variateurs de fréquence 380-500 V avec un courant continu de 2,15 kV maximum et les variateurs de fréquence 525-690 V avec un courant continu de 2,525 kV pendant une seconde entre ce court-circuit et le châssis.

**AVERTISSEMENT**

**En cas d'essai de haute tension de toute l'installation, interrompre les raccordements secteur et moteur si les courants de fuite sont trop élevés.**

## 6.7.2 Mise à la terre

**Noter les points de base suivants lors de l'installation d'un variateur de fréquence, afin d'obtenir la compatibilité électromagnétique (CEM).**

- Mise à la terre de sécurité : le courant de fuite du variateur de fréquence est élevé. L'appareil doit être correctement mis à la terre par mesure de sécurité. Respecter les réglementations de sécurité locales.

- Mise à la terre hautes fréquences : raccourcir au maximum les liaisons de mise à la terre.

Un manuel distinct pour le Logiciel de programmation MCT 10 est disponible.

<span id="page-132"></span>

Relier les différents systèmes de mise à la terre en réduisant le plus possible l'impédance des conducteurs. Pour ce faire, le conducteur doit être le plus court possible et la surface doit être la plus grande possible. Installer les armoires métalliques des différents appareils sur la plaque arrière de l'armoire avec l'impédance HF la plus faible possible. Cela permet d'éviter une tension différentielle à hautes fréquences entre les différents dispositifs et la présence d'interférences radioélectriques dans les éventuels câbles de raccordement entre les appareils. Les interférences radioélectriques sont ainsi réduites.

Afin d'obtenir une faible impédance HF, utiliser les boulons de montage des dispositifs en tant que liaison hautes fréquences avec la plaque arrière. Il est nécessaire d'éliminer la peinture isolante ou équivalente aux points de montage.

## 6.7.3 Mise à la terre de sécurité

Le courant de fuite du variateur de fréquence est important. L'appareil doit être mis à la terre correctement par mesure de sécurité conformément à la norme EN 50178.

**AVERTISSEMENT**

**Le courant de fuite à la terre du variateur de fréquence dépasse 3,5 mA. Afin de s'assurer que le câble de terre présente une bonne connexion mécanique à la mise à la terre (borne 95), la section du câble doit être d'au moins 10 mm**<sup>**2**</sup> **ou être composée de 2 câbles de terre nominaux terminés séparément.**

Pour les unités présentant une protection nominale IP20, IP21 ou IP54, il convient de protéger le risque de formation d'étincelles comme suit :

- Vérifier quelles options relais sont installées le cas échéant. La seule option relais autorisée est la carte relais étendue MCB 113.

![](../_img/p0132-11.png){width=308px}

**Illustration 6.61 Emplacement des fiches relais, pos. 8 et 9**

## 6.7.4 Installation selon les critères ADN

La déclaration du fabricant est disponible sur demande.

Les unités présentant une protection nominale contre les infiltrations IP55 (NEMA 12) ou supérieure empêchent la formation d'étincelles et sont classées dans la catégorie des appareils électriques limitant le risque d'explosion conformément à l'Accord européen relatif au transport international des marchandises dangereuses par voie de navigation intérieure (ADN).

Pour les unités présentant une protection nominale IP20, IP21 ou IP54, il convient de protéger le risque de formation d'étincelles comme suit :

- Ne pas installer d'interrupteur de secteur

- Vérifier que le par. 14-50 Filtre RFI est réglé sur [1] Actif.

- Retirer toutes les fiches relais marquées RELAY. Voir l'Illustration 6.61.

<span id="page-133"></span>
