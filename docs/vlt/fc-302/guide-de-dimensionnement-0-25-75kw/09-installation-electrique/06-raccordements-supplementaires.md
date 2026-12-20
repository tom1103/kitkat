# 9.6 Raccordements supplémentaires

## 9.6.1 Relais

### Relais 1

- Borne 01 : commune

- Borne 02 : normalement ouverte 240 V

- Borne 03 : normalement fermée 240 V

### Relais 2 (Pas FC 301)

- Borne 04 : commune

- Borne 05 : normalement ouverte 400 V

- Borne 06 : normalement fermée 240 V

Les relais 1 et 2 sont programmés aux par. 5-40 Fonction relais, 5-41 Relais, retard ON et 5-42 Relais, retard OFF.

Sorties relais complémentaires grâce au module d'options de relais MCB 105.

![](../_img/p0139-22.png){width=308px}

*Illustration 9.42 Bornes de raccordement relais*

**9 9**

<span id="page-140"></span>

![](../_img/p0140-03.png){width=308px}

**Illustration 9.43 Bornes de raccordement relais (Protections de types C1 et C2).**

![](../_img/p0140-05.png){width=305px}

**Illustration 9.44 Bornes de raccordement relais (Protections de types A5, B1 et B2).**

## 9.6.2 Sectionneurs et contacteurs

Assemblage de la protection IP55/NEMA type 12 (protection de type A5) avec sectionneur secteur

L'interrupteur de secteur est placé sur le côté gauche des protections de types B1, B2, C1 et C2. Sur la protection A5, il se trouve à droite.

![](../_img/p0140-10.png){width=308px}

**Illustration 9.45 Emplacement de l'interrupteur de secteur**

![](../_img/p0140-12.png){width=313px}

**Illustration 9.46 Connexions des bornes pour A4, A5, B1, B2**

<span id="page-141"></span>

![](../_img/p0141-03.png){width=311px}

**Illustration 9.47 Connexions des bornes pour C1, C2**

## 9.6.4 Résistance de freinage

Le câble de raccordement à la résistance de freinage doit être blindé et la longueur maximale entre le variateur de fréquence et la barre de courant continu est limitée à 25 m.

1. Relier le blindage à la plaque conductrice arrière du variateur de fréquence et à l'armoire métallique de la résistance de freinage à l'aide d'étriers de serrage.

2. Dimensionner la section du câble de la résistance de freinage en fonction du couple de freinage.

Les bornes 81 et 82 sont des bornes de résistance de freinage.

**AVIS!**

## 9.6.3 Répartition de la charge

La borne de bus CC est utilisée pour une alimentation CC de secours, le circuit intermédiaire étant fourni par une source externe. Elle utilise les bornes 88 et 89.

Le câble de raccordement doit être blindé et la longueur maximale entre le variateur de fréquence et la barre de courant continu est limitée à 25 m. La répartition de la charge permet de relier le circuit intermédiaire de plusieurs variateurs de fréquence.

**ATTENTION**

**Noter la présence de tensions allant jusqu'à 1 099 V CC sur les bornes. La répartition de la charge nécessite un équipement supplémentaire et implique certaines précautions à prendre en matière de sécurité.**

**ATTENTION**

**Noter que la coupure du secteur peut ne pas isoler le variateur de fréquence en raison de la connexion du circuit intermédiaire.**

**En cas de court-circuit dans le frein IGBT, empêcher la perte de puissance dans la résistance de freinage en utilisant un interrupteur de secteur ou un contacteur afin de déconnecter le variateur de fréquence du secteur. Seul le variateur de fréquence doit contrôler le contacteur.**

**ATTENTION**

**Noter que des tensions pouvant atteindre 1 099 V CC peuvent se produire aux bornes, selon la tension d'alimentation.**

## 9.6.5 Logiciel PC

Le PC est connecté via un câble USB standard (hôte/ dispositif) ou via l'interface RS-485.

L'USB est un bus série utilisant 4 fils blindés dont la broche 4 (terre) est reliée au blindage du port USB du PC. Avec la connexion d'un PC à un variateur de fréquence via le câble USB, il existe un risque d'endommagement du contrôleur hôte USB du PC. Tous les PC standard sont fabriqués sans isolation galvanique au niveau du port USB. Toute différence de potentiel à la terre liée au non-respect des recommandations décrites dans le Manuel d'utilisation (Raccordement au secteur CA) peut endommager le contrôleur hôte USB via le blindage du câble USB.

<span id="page-142"></span>

Il est conseillé d'utiliser un isolateur USB avec isolation galvanique pour protéger le contrôleur hôte USB du PC contre les différences de potentiel à la terre lors de la connexion du PC à un variateur de fréquence via un câble USB.

Il est déconseillé d'utiliser un câble de puissance PC avec une fiche de terre lorsque le PC est connecté au variateur de fréquence via un câble USB. En effet, il réduit la différence de potentiel à la terre, mais ne supprime pas toutes les différences liées à la connexion de la terre et du blindage au port USB du PC.

**Transfert de données du PC vers le variateur de fréquence via le Logiciel de programmation MCT 10**

1. Connecter un PC à l'unité via le port de communication USB.

2. Ouvrir le Logiciel de programmation MCT 10.

3. Sélectionner Ouvrir – les fichiers archivés s'affichent.

4. Ouvrir le fichier approprié.

5. Choisir Écrire au variateur.

Tous les paramètres sont maintenant transférés vers le variateur de fréquence.

Un manuel distinct pour le Logiciel de programmation MCT 10 est disponible. Le télécharger à partir de [www.danfoss.com/BusinessAreas/DrivesSolutions/Software-](http://www.danfoss.com/BusinessAreas/DrivesSolutions/Softwaredownload/) [download/.](http://www.danfoss.com/BusinessAreas/DrivesSolutions/Softwaredownload/)

### 9.6.5.2 MCT 31

L'outil informatique de calcul des harmoniques MCT 31 simplifie l'estimation de la distorsion harmonique dans une application donnée. Il est possible de calculer la distorsion harmonique des variateurs de fréquence Danfoss ou d'une autre marque équipés de dispositifs de réduction des harmoniques supplémentaires, tels que des filtres AHF Danfoss et des redresseurs à 12-18 impulsions.

### 9.6.5.1 MCT 10

Pour contrôler le variateur de fréquence à partir d'un PC, installer le Logiciel de programmation MCT 10.

### Stockage des données dans le PC via le Logiciel de programmation MCT 10

1. Connecter un PC à l'unité via le port de communication USB.

2. Ouvrir le Logiciel de programmation MCT 10.

Le logiciel MCT 31 peut également être téléchargé à [l'adresse www.danfoss.com/BusinessAreas/DrivesSolutions/](http://www.danfoss.com/BusinessAreas/DrivesSolutions/Softwaredownload/) [Softwaredownload/.](http://www.danfoss.com/BusinessAreas/DrivesSolutions/Softwaredownload/)

### 9.6.5.3 Logiciel de calcul des harmoniques (HCS)

HCS est une version avancée de l'outil de calcul d'harmoniques. Les résultats calculés sont comparés aux normes en vigueur et peuvent être imprimés ultérieurement.

[Consulter le www.danfoss-hcs.com/Default.asp?LEVEL=START](http://www.danfoss-hcs.com/Default.asp?LEVEL=START)

3. Sélectionner le port USB dans la section Réseau.

4. Sélectionner Copier.

5. Sélectionner la section Projet.

6. Sélectionner Coller.

7. Sélectionner Enregistrer sous.

Tous les paramètres sont maintenant stockés.

<span id="page-143"></span>
