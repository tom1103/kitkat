# 10.16 Installation selon critères CEM

Pour exécuter une installation conforme aux critères de CEM, se reporter aux instructions fournies dans le manuel d'utilisation. Pour voir un exemple d'une installation conforme CEM, voir l'Illustration 10.29.

**AVIS!**

## EXTRÉMITÉS BLINDÉES TORSADÉES (QUEUES DE COCHON)

### Les extrémités blindées torsadées augmentent

**l'impédance du blindage à des fréquences élevées, ce qui réduit l'effet du blindage et accroît le courant de fuite. Utiliser des brides pour blindage intégrées afin d'éviter des extrémités blindées torsadées.**

- En cas d'utilisation avec des relais, des câbles de commande, une interface signal, un bus de terrain ou un frein, raccorder le blindage au boîtier aux deux extrémités. Si le chemin de mise à la terre présente une impédance élevée, est bruité ou est porteur de courant, rompre le raccordement du blindage à 1 extrémité pour éviter des boucles de courant à la terre.

**10 10**

- Réacheminer les courants vers l'unité à l'aide d'une plaque de montage métallique. Assurer un bon contact électrique à partir de la plaque de montage à travers les vis de montage et jusqu'au châssis du variateur.

- Utiliser des câbles blindés pour les câbles de puissance du moteur. Il est aussi possible

<span id="page-192"></span>

d'utiliser des câbles de moteur non blindés au sein d'un conduit métallique.

**AVIS!**

## CÂBLES BLINDÉS

**Si ni câbles blindés ni conduits métalliques ne sont utilisés, l'unité et l'installation ne satisfont pas aux limites réglementaires relatives aux niveaux d'émission de radiofréquence (RF).**

- Veiller à utiliser des câbles de moteur et de résistance de freinage aussi courts que possible pour réduire le niveau d'interférences émises par le système dans son ensemble.

- Éviter de placer les câbles de moteur et de résistance de freinage à côté de câbles sensibles aux perturbations.

- Pour les lignes de communication et de commande, suivre les normes du protocole de communication spécifique. Par exemple, pour la connexion USB, il convient d'utiliser des câbles blindés, mais pour la connexion RS485/Ethernet, des câbles UTP blindés ou non blindés peuvent être utilisés.

**AVIS!**

## INTERFÉRENCES CEM

**Utiliser des câbles blindés pour le câblage du moteur et le câblage de commande. S'assurer de séparer les câbles d'alimentation, du moteur et de commande les uns des autres. Toute mauvaise isolation de ces câbles risque de provoquer une baisse de la performance ou un comportement inattendu. Il faut au moins 200 mm (7,9 po) d'espace entre les câbles d'entrée, de moteur et de commande.**

**AVIS!**

## INSTALLATION À HAUTE ALTITUDE

**Il existe un risque de surtension. L'isolation entre les composants et les pièces critiques peut s'avérer insuffisante et ne pas satisfaire aux exigences PELV. Réduire le risque de surtension en utilisant des dispositifs de protection externes ou une isolation galvanique.**

**Pour les installations au-dessus de 2 000 m (6 500 pi) d'altitude, contacter Danfoss concernant la norme PELV.**

- S'assurer que toutes les connexions de borne de commande sont PELV.

<span id="page-193"></span>

**AVIS!**

## CONFORMITÉ PELV

**Éviter les électrocutions en utilisant une alimentation électrique de type PELV (tension extrêmement basse) et en respectant les réglementations PELV locales et nationales.**

![](../_img/p0193-06.png){width=484px}

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1</td><td>PLC</td><td>10</td><td>Câble secteur (non blindé)</td></tr>
<tr><td>2</td><td>Câble d'égalisation de 16 mm² (6 AWG) minimum</td><td>11</td><td>Contacteur de sortie</td></tr>
<tr><td>3</td><td>Câbles de commande</td><td>12</td><td>Isolation de câble dénudée</td></tr>
<tr><td>4</td><td>Au moins 200 mm (7,9 po) entre les câbles de commande, de moteur et secteur.</td><td>13</td><td>Barre omnibus de mise à la terre commune. Respecter les réglementations nationales et locales relatives à la mise à la terre d'armoire.</td></tr>
<tr><td>5</td><td>Alimentation secteur</td><td>14</td><td>Résistance de freinage</td></tr>
<tr><td>6</td><td>Surface nue (non peinte)</td><td>15</td><td>Boîtier métallique</td></tr>
<tr><td>7</td><td>Rondelles éventail</td><td>16</td><td>Raccordement au moteur</td></tr>
<tr><td>8</td><td>Câble de la résistance de freinage (blindé)</td><td>17</td><td>Moteur</td></tr>
<tr><td>9</td><td>Câble du moteur (blindé)</td><td>18</td><td>Presse-étoupe CEM</td></tr>
</table>
</div>

**Illustration 10.29 Exemple d'une installation conforme CEM**

<span id="page-194"></span>
