# 4 Série iC7 Danfoss

## 4.1 Vue d’ensemble

La série Danfoss iC7 se compose de trois produits qui combinent matériel et logiciel :

- iC7-Automation

- iC7-Hybrid

- iC7-Marine

La série se compose de trois variantes matérielles :

- Variateurs de fréquence

- Variateurs en armoire

- Modules système

Les variateurs disposent d’une application logicielle préinstallée répondant aux besoins de l’application prévue. Il est possible d’acquérir d’autres ensembles d’application logicielle, et certaines applications logicielles ne sont disponibles que pour des variantes matérielles spécifiques. Les ensembles d’application logicielle disponibles pour les variateurs de fréquence iC7-Automation sont appelés **Industrie** et **Motion** .

Pour plus d’informations sur l’application logicielle disponible pour les variateurs de fréquence, se reporter au _Guide d’application Industrie de la série iC7_ et au _Guide d’application Motion de la série iC7_ .

## 4.2 Écoconception des systèmes de variateur de puissance

### 4.2.1 Vue d’ensemble

L’efficacité énergétique de l’ensemble du système est importante et est couverte par la norme internationale CEI 61800-9-2. Dans certains endroits, tels que l’Espace économique européen, le respect des normes minimales d’efficacité est réglementé et constitue une exigence légale.

Les variateurs de fréquence sont classés selon les classes d’efficacité IE0 à IE2 conformément à la norme CEI 61800-9-2. Selon la norme, les pertes de puissance sont calculées en pourcentage de la puissance de sortie apparente nominale à 8 points de charge, comme indiqué dans Illustration 1.

Avec des informations sur d’autres éléments du système, ces informations peuvent être utilisées pour calculer l’efficacité au niveau du système (IES).

Les éléments à l’origine des pertes sont décrits dans 4.2.2 <u>Pertes de puissance et efficacité.</u>

![](_img/p0020-19.png){width=683px}

*Illustration 1: Point de fonctionnement selon la norme CEI 61800-9-2*

**A** Courant relatif producteur de couple **B** Fréquence nominale relative du stator du moteur

<span id="page-21"></span>

Le variateur de fréquence est étiqueté avec la classe d’efficacité et les pertes de puissance à 100 % du courant nominal de production de couple et 90 % de la fréquence nominale du stator du moteur.

<u>[MyDrive® ecoSmart™ peut être utilisé pour :](https://ecosmart.mydrive.danfoss.com)</u>

- Rechercher les données de charge partielle telles que définies dans la norme CEI 61800-9-2.

- Calculer la classe d’efficacité et l’efficacité à charge partielle du variateur de fréquence et du système de variateur de puissance (systèmes composés d’un variateur de fréquence, d’un moteur et de filtres de sortie).

- Créer un rapport consignant les données de perte de charge partielle et la classe d’efficacité IE et IES.

### 4.2.2 Pertes de puissance et efficacité

Les éléments provoquant une perte de puissance dans le système sont indiqués dans l’Illustration 2.

![](_img/p0021-08.png){width=682px}

**Illustration 2: Conception du système de variateur**

Le variateur de fréquence lui-même ne fournit qu’une partie des pertes totales du système. Les composants suivants peuvent entraîner des pertes dans le système :

- Câble d’alimentation réseau

- Filtre d’entrée externe (en option)

- Variateur de fréquence (y compris filtres intégrés)

- Filtre de sortie externe (en option)

- Câble moteur

- Moteur

Les pertes dans le câble d’alimentation réseau sont principalement dues à la résistance ohmique du câble. Pour minimiser les pertes, la longueur du câble doit être courte et adaptée au courant nominal.

Les filtres d’entrée ajoutés en externe ajoutent des pertes dans le système. Des réactances de ligne utilisées pour équilibrer la charge de phase fournissent des pertes dépendant de la charge allant jusqu’à 1-2 % de la pleine puissance. Des filtres harmoniques dédiés ont des pertes de 2 à 5 % de la puissance maximale. La réduction de la distorsion harmonique réduit les pertes au niveau du câblage externe et des transformateurs, ce qui réduit les pertes du système.

La perte du variateur de fréquence, également appelé module d’entraînement basique (BDM), dépend de la charge. Les classifications [spécifiques et les données de perte de puissance sont indiquées sur l’étiquette du produit et sont détaillées dans MyDrive® ecoSmart™.](https://ecosmart.mydrive.danfoss.com)

Des informations spécifiques sur le variateur de fréquence sont disponibles au point 8.7 <u>Données d’efficacité énergétique.</u>

<span id="page-22"></span>

Des filtres de sortie raccordés en externe augmentent les pertes sur le système :

- Des filtres sinus suppriment le modèle de modulation d’impulsions en durée (PWM) de la fréquence de sortie, ce qui entraîne une sortie de forme sinusoïdale. La perte résultante dépend de la charge et peut atteindre 1 à 1,5 % de la puissance maximale. L’utilisation d’un filtre sinus dans les installations comportant de longs câbles moteur permet de réduire les pertes de câble.

- Les filtres dU/dt augmentent le temps de montée du modèle PWM, limitant dU/dt. Par conséquent, les filtres introduisent une perte dans le système. La perte dépend de la charge et peut atteindre 0,5 à 1 % de la puissance maximale.

- Des noyaux de mode commun atténuent le bruit haute fréquence dans le câble moteur. Par conséquent, une légère perte de puissance est ajoutée au système.

Les pertes dans le câble moteur sont principalement causées par des pertes ohmiques, mais en raison de la fréquence de commutation du variateur de fréquence, les pertes sont également causées par le couplage capacitif entre les phases et à la terre. Les pertes dues au couplage capacitif peuvent être réduites en sélectionnant soigneusement le câble moteur et en maintenant la longueur du câble aussi courte que possible. Si un filtre sinus est utilisé sur la sortie du variateur de fréquence, la perte causée par la charge capacitive est réduite.

Les pertes du moteur dépendent du type de moteur et de la catégorie d’efficacité sélectionnés. La norme CEI 60034-30-1 définit les différentes classes d’efficacité de IE1 à IE4.

<span id="page-23"></span>
