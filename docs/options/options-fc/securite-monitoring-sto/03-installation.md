# 3 Installation

## 3.1 Consignes de sécurité

**ATTENTION**

**3 3**

### DANGER ÉLECTRIQUE

**L’utilisateur ou l’installateur électrique a pour responsabilité de veiller à une mise à la terre correcte et à la conformité aux réglementations de sécurité locales et nationales en vigueur.**

Voir le chapitre 2 Sécurité et le manuel d’utilisation/les guides du variateur de fréquence concerné. Il faut également toujours respecter les consignes fournies par le fabricant du moteur.

## 3.2 Installation de la fonction STO

Pour le raccordement du moteur, le raccordement au réseau CA et le câblage de commande, respecter les instructions d’installation sûre disponibles dans le manuel d’utilisation/les guides du variateur de fréquence.

Pour l’installation avec la VLT<sup>®</sup> PTC Thermistor Card MCB 112 certifiée Ex, voir le chapitre 3.3 Installation en association avec la VLT<sup>®</sup> PTC Thermistor Card MCB 112.

**Illustration 3.2 Cavalier entre les bornes 13 (24 V) et 37 (FCD 302).**

Activer la fonction STO en procédant comme suit :

1. Retirer le fil cavalier entre les bornes de commande 37 et 12 ou 13. La coupure ou la rupture du cavalier n’est pas suffisante pour éviter les courts-circuits. (Voir le cavalier sur l’Illustration 3.1)

![](_img/p0009-15.png){width=282px}

![](_img/p0009-16.png){width=8px}

2. Connecter p. ex. un relais de surveillance de sécurité externe via une fonction de sécurité NO à la borne 37 (STO) et à la borne 12 ou 13 (24 V CC). Des exemples de raccordement et d’application sont présentés au chapitre 5 Exemples d’applications.

3. Procéder au câblage en respectant les instructions fournies dans le manuel d’utilisation/les guides du variateur de fréquence.

**Illustration 3.1 Cavalier entre les bornes 12/13 (24 V) et 37 (tous les variateurs de fréquence sauf FCD 302).**

<span id="page-10"></span>

- 3.3 Installation en association avec la VLT<sup>®</sup> PTC Thermistor Card MCB 112

**AVIS!**

**La combinaison de la VLT**<sup>®</sup> **PTC Thermistor Card MCB 112 et de la fonction STO est disponible uniquement pour les VLT**<sup>®</sup> **HVAC Drive FC 102, VLT**<sup>®</sup> **AQUA Drive FC 202, VLT**<sup>®</sup> **AutomationDrive FC 302 et VLT**<sup>®</sup> **AutomationDrive FC 301 avec boîtier de taille A1**

La VLT<sup>®</sup> PTC Thermistor Card MCB 112 utilise la borne 37 comme canal de déconnexion lié à la sécurité.

- Veiller à ce que la sortie X44/12 du MCB 112 soit liée (opérateur AND) au capteur lié à la sécurité (p. ex. le bouton d’arrêt d’urgence et le commutateur de sécurité) qui active la fonction STO. Cela signifie que la sortie vers la borne 37 de la fonction STO est HAUTE (24 V) uniquement si le signal provenant de la sortie X44/12 du MCB 112 et le signal du capteur lié à la sécurité sont HAUTS. Si au moins un des deux signaux est BAS, la sortie vers la borne 37 devient BASSE également.

- Veiller à ce que le dispositif de sécurité avec la logique AND soit conforme au niveau de sécurité nécessaire.

- Le court-circuit protège la connexion de la sortie du dispositif de sécurité avec logique AND sûre à la borne 37 de la fonction STO (voir l’Illustration 3.3).

![](_img/p0010-10.png){width=306px}

**Illustration 3.3 Combinaison d’une fonction STO et d’une application MCB 112**

L’Illustration 3.3 présente une entrée de redémarrage pour le dispositif de sécurité externe. Cela signifie que dans cette installation, le paramétre 5-19 Terminal 37 Safe Stop peut être réglé sur la valeur [7] PTC 1 & relais W ou [8] PTC 1 et relais A/W. Voir le manuel d’utilisation de la VLT<sup>®</sup> PTC Thermistor Card MCB 112 pour plus d’informations.

<span id="page-11"></span>
