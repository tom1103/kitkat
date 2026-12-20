# 9.7 Informations moteur supplémentaires

## 9.7.1 Câble moteur

Le variateur de fréquence permet d'utiliser tous les types de moteurs asynchrones triphasés standard. Le réglage effectué en usine correspond à une rotation dans le sens horaire quand la sortie du variateur de fréquence est raccordée comme suit :

![](../_img/p0143-06.png){width=155px}

![](../_img/p0143-07.png){width=153px}

![](../_img/p0143-08.png){width=154px}

**Illustration 9.49 Connexions des bornes pour une rotation dans le sens horaire et dans le sens antihoraire**

Le sens de rotation peut être modifié en inversant deux phases dans le câble du moteur ou en changeant le réglage du par. 4-10 Direction vit. moteur.

## 9.7.2 Raccordement de plusieurs moteurs

**AVIS!**

**Des problèmes peuvent survenir au démarrage et à vitesse réduite, si les dimensions des moteurs sont très différentes, parce que la résistance ohmique relativement grande dans le stator des petits moteurs entraîne une tension supérieure au démarrage et à vitesse réduite.**

Le variateur de fréquence peut commander plusieurs moteurs montés en parallèle. Il convient de noter les points suivants en cas d'utilisation d'un raccordement en parallèle des moteurs :

- Le mode VCC<sup>plus</sup> peut être utilisé dans certaines applications.

- La valeur du courant total consommé par les moteurs ne doit pas dépasser la valeur du courant de sortie nominal IINV du variateur de fréquence.

- Ne pas utiliser de raccord commun des joints pour les câbles longs (voir l'Illustration 9.51).

- La longueur totale de câble du moteur spécifiée dans le Tableau 5.2 est valable tant que les câbles parallèles restent courts (moins de 10 m chacun) (voir les Illustration 9.53 et Illustration 9.54).

- Tenir compte de la chute de tension dans les câbles du moteur (voir l'Illustration 9.54).

- Pour les longs câbles parallèles, utiliser un filtre LC (voir l'Illustration 9.54).

- Pour les longs câbles sans raccordement parallèle, voir l'Illustration 9.55.

**AVIS!**

**Quand les moteurs sont connectés en parallèle, le par. 1-02 Source codeur arbre moteur ne peut pas être utilisé et le par. 1-01 Principe Contrôle Moteur doit être réglé sur [0] U/f.**

Le contrôle de la rotation du moteur peut être effectué à l'aide du par. 1-28 Ctrl rotation moteur et en suivant les étapes indiquées sur l'affichage.

<span id="page-144"></span>

![](../_img/p0144-03.png){width=8px}

![](../_img/p0144-04.png){width=188px}

**Illustration 9.50 Raccord commun des joints pour câbles courts**

![](../_img/p0144-06.png){width=308px}

*Illustration 9.51 Raccord commun des joints pour câbles longs*

*Illustration 9.52 Câbles parallèles sans charge*

![](../_img/p0144-07.png){width=307px}

*Illustration 9.53 Câbles parallèles avec charge*

![](../_img/p0144-08.png){width=308px}

*Illustration 9.54 Filtre LC pour longs câbles parallèles*

![](../_img/p0144-09.png){width=290px}

![](../_img/p0144-10.png){width=8px}

**Illustration 9.55 Longs câbles des connexions en série**

<span id="page-145"></span>

### Installation électrique Manuel de configuration

|**Types de**<br>**protection**|**Puissance [kW]**|**Tension [V]**|**1 câble [m]**|**2 câbles [m]**|**3 câbles [m]**|**4 câbles [m]**|
|---|---|---|---|---|---|---|
|||400|150|45|8|6|
|A1, A2, A4, A5|0.37-0.75|500|150|7|4|3|
|A2, A4, A5|1.1-1.5|400|150|45|20|8|
|||500|150|45|5|4|
|||400|150|45|20|11|
|A2, A4, A5|2,2-4|500|150|45|20|6|
|||400|150|45|20|11|
|A3, A4, A5|5.5-7.5|500|150|45|20|11|
|B1, B2, B3, B4,||400|150|75|50|37|
|C1, C2, C3, C4|11-75|500|150|75|50|37|
|A3|1.1-7.5|525-690|100|50|33|25|
|B4|11-30|525-690|150|75|50|37|
|C3|37-45|525-690|150|75|50|37|

**Tableau 9.19 Longueur de câble max. pour chaque câble parallèle**

**9 9**

<span id="page-146"></span>
