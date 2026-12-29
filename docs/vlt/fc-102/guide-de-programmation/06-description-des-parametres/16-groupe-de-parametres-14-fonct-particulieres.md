# 6.16 Groupe de paramètres 14- Fonct.particulières

## 6.16.1 14-0* Commut.onduleur

14-00 Type modulation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>–</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner le type de modulation : 60°AVM ou SFAVM.

|**REMARQUE**<br>Le variateur peut ajuster automatiquement le type de modulation afin d’éviter un arrêt.|
|---|
|**Option**<br>**Nom**<br>**Description**|
|[0]<br>60 AVM|
|[1]<br>SFAVM|

<span id="page-358"></span>

#### 14-01 Fréq. commut.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>–</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner la fréquence de commutation du variateur. Il est possible de minimiser le bruit acoustique du moteur en réglant la fréquence de commutation. La valeur par défaut dépend de la puissance.

**REMARQUE**

La valeur de la fréquence de sortie du variateur ne doit jamais dépasser 10 % de la fréquence de commutation. Lorsque le moteur tourne, régler la fréquence de commutation au paramètre 14-01 Fréq. commut. afin de minimiser le bruit du moteur.

**REMARQUE**

Pour éviter un arrêt, le variateur peut adapter automatiquement la fréquence de commutation.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>1,0 kHz</td><td></td></tr>
<tr><td>[1]</td><td>1,5 kHz</td><td></td></tr>
<tr><td>[2]</td><td>2,0 kHz</td><td></td></tr>
<tr><td>[3]</td><td>2,5 kHz</td><td></td></tr>
<tr><td>[4]</td><td>3,0 kHz</td><td></td></tr>
<tr><td>[5]</td><td>3,5 kHz</td><td></td></tr>
<tr><td>[6]</td><td>4,0 kHz</td><td></td></tr>
<tr><td>[7]</td><td>5,0 kHz</td><td></td></tr>
<tr><td>[8]</td><td>6,0 kHz</td><td></td></tr>
<tr><td>[9]</td><td>7,0 kHz</td><td></td></tr>
<tr><td>[10]</td><td>8,0 kHz</td><td></td></tr>
<tr><td>[11]</td><td>10,0 kHz</td><td></td></tr>
<tr><td>[12]</td><td>12,0 kHz</td><td></td></tr>
<tr><td>[13]</td><td>14,0 kHz</td><td></td></tr>
<tr><td>[14]</td><td>16,0 kHz</td><td></td></tr>
</table>
</div>

#### 14-02 Fréq.comm./Fréq.sortie

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 15 à 590 Hz</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

<span id="page-359"></span>

Régler la fréquence à laquelle le type de modulation passe de SFAVM à 60 AVM. Régler une valeur pour maintenir les moteurs à grande vitesse en mode SFAVM pendant la rampe d’accélération et le fonctionnement à basse vitesse. La valeur à régler dépend du moteur. La fréquence de changement de type de modulation peut être réglée lorsque le paramètre 14-00 Type de modulation est réglé sur [0] 60 AVM.

#### 14-03 Surmodulation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Inactif</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

||**REMARQUE**|
|---|---|
|La surmodulation entraîne une ondulation du couple accrue alors que les harmoniques augmentent.||
|**Option**|**Nom**<br>**Description**|
|[0]*|Inactif<br>Sélectionner[0] Inactifpour que la tension de sortie ne soit pas<br>surmodulée afin d’éviter toute ondulation du couple sur l’arbre<br>moteur.|
|[1]|Actif<br>Sélectionner[1] Actifpour activer la fonction de surmodulation<br>pour la tension de sortie. C’est le bon choix lorsqu’il est nécessaire<br>d’avoir une tension de sortie supérieure à 95 % de la tension<br>d’entrée (typique en cas de fonctionnement sursynchrone). La<br>tension de sortie est augmentée selon le degré de surmodulation.<br>Le contrôle en principe de contrôle de flux fournit un courant de<br>sortie jusqu’à 98 % du courant d’entrée, indépendamment du<br>paramètre 14-03 Surmodulation.|
|[2]|User defined<br>L’indice de modulation fait référence à la relation entre la tension<br>du moteur et la tension du bus CC. Une surmodulation élevée<br>augmente la tension du moteur et optimise le couple moteur et<br>le rendement en réduisant le courant du moteur. Un indice de<br>modulation élevé augmente le risque d’ondulation du couple sur<br>l’arbre moteur. Dans les applications où l’ondulation du couple<br>se produit, il peut être bénéfique de désactiver la surmodulation.<br>Il est possible de configurer le process dans la plage définie au<br>paramètre 40-55 Modulation Index.|

#### 14-04 Surperposition MLI

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Inactif</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Inactif</td><td>Pas de modification du bruit acoustique de commutation du moteur.</td></tr>
<tr><td>[1]</td><td>Actif</td><td>Sélectionner pour réduire le bruit acoustique du moteur.</td></tr>
</table>
</div>

![](../_img/p0359-07.png){width=720px}

<span id="page-360"></span>

#### 14-05 PWM Generation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Standard</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Utiliser ce paramètre uniquement en mode VVC+ et U/f. En cas de fonctionnement avec un faible rapport entre la fréquence de commutation et la fréquence de sortie (particulièrement proche ou <10:1), il est possible d’améliorer la résolution de la modulation PWM et d’optimiser la tension de sortie.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Standard</td><td>Utiliser ce réglage pour les moteurs standard.</td></tr>
<tr><td>[1]</td><td>Double update</td><td>Met à jour le type de PWM deux fois par période de commutation. Sélectionner cette option pour obtenir une onde sinusoïdale plus optimale et une légère augmentation de la tension de sortie.</td></tr>
</table>
</div>

## 6.16.2 14-1* Mains On/Off

Ce groupe de paramètres contient des paramètres de configuration de la surveillance et la gestion d’un défaut réseau. Si un défaut réseau apparaît, le variateur tente de continuer de manière contrôlée jusqu’à ce que la puissance du bus CC disparaisse.

#### 14-10 Panne secteur

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Pas de fonction</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Lorsque le paramètre 1-00 Mode Config. est réglé sur [2] Torque, les options suivantes sont inactives :

- [1] Décélération ctrlée

- [5] Sauv. cinétiq&alarm

- [7] Kin. back-up, trip w recovery

**REMARQUE**

Ce paramètre ne peut pas être modifié lorsque le moteur est en marche.

Le paramètre 14-10 Panne secteur est généralement utilisé lors d’interruptions réseau (creux de tension) très brèves. À une charge totale et avec une brève interruption de la tension, la tension CC des condensateurs principaux chute rapidement. Pour les variateurs plus grands, il suffit de quelques millisecondes pour que le niveau CC baisse à environ 373 V CC et que les IGBT se déclenchent et perdent le contrôle du moteur. Lorsque l’alimentation réseau est rétablie et que les IGBT redémarrent, la fréquence de sortie et le vecteur de tension ne correspondent plus à la vitesse/fréquence du moteur ; il en résulte normalement une surtension ou un surcourant, qui déclenche une alarme verrouillée. Le paramètre 14-10 Panne secteur peut être programmé pour éviter cette situation. Sélectionner la fonction selon laquelle le variateur doit agir lorsque le seuil du paramètre 14-11 Tension secteur à la panne secteur est atteint.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Pas de fonction</td><td>Le variateur ne compense pas une interruption du réseau. La tension sur le bus CC chute rapidement et le contrôle moteur est</td></tr>
</table>
</div>

![](../_img/p0360-17.png){width=701px}

<span id="page-361"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td></td><td></td><td>perdu en quelques millisecondes ou secondes. Cette situation entraîne une alarme verrouillée.</td></tr>
<tr><td>[1]</td><td>Décélération ctrlée</td><td>Le variateur conserve le contrôle du moteur et effectue une rampe de décélération contrôlée à partir du paramètre 14-11 Tension secteur à la panne secteur. Si le paramètre 2-10 Fonction Frein et Surtension est [0] Inactif ou [2] Frein CA, la rampe suit<br>la rampe de surtension. Si le paramètre 2-10 Fonction Frein et Surtension est [1] Freinage résistance, la rampe suit le réglage<br>du paramètre 3-81 Temps rampe arrêt rapide. Cette sélection est utile dans les applications de pompe, où l’inertie est faible et la friction importante. Lorsque le réseau est rétabli, la fréquence<br>de sortie accélère le moteur jusqu’à la vitesse de référence.<br>Si la coupure réseau est prolongée, la rampe de décélération contrôlée peut réduire la fréquence de sortie jusqu’à 0 tr/min et, au rétablissement du réseau, l’application accélère de 0 tr/min<br>à la vitesse de référence précédente via la rampe d’accélération normale. Si l’énergie dans le bus CC disparaît avant que le moteur ne décélère jusqu’à 0, le moteur passe en roue libre. <strong>Limitation :</strong> Voir le texte de présentation de ce paramètre.</td></tr>
<tr><td>[3]</td><td>Roue libre</td><td>Les centrifugeuses peuvent fonctionner pendant une heure sans alimentation. Dans ces cas-là, il est possible de sélectionner une fonction roue libre lors de l’interruption de réseau, associée à un démarrage à la volée au rétablissement du réseau.</td></tr>
<tr><td>[4]</td><td>Sauvegarde cinétique</td><td>La sauvegarde cinétique garantit que le variateur continue<br>de fonctionner tant qu’il reste de l’énergie dans le système<br>due à l’inertie du moteur et de la charge. Ceci est permis par<br>la conversion de l’énergie mécanique dans le bus CC et par le maintien du contrôle du variateur et du moteur. L’exploitation contrôlée peut donc être prolongée, en fonction de l’inertie dans le système. Pour les ventilateurs, cela dure généralement plusieurs secondes ; pour les pompes, jusqu’à 2 s ; et pour les compresseurs, seulement une fraction de seconde. De nombreuses applications industrielles peuvent prolonger l’exploitation contrôlée de plusieurs secondes, ce qui suffit souvent au rétablissement du réseau.<br>UDCU[DVC] A B C D E A e30bc918.10 SP-11*1.35<br>n [RPM] t [S]<br>Ref<br>t [S]<br><strong>Illustration 68: Sauvegarde cinétique</strong></td></tr>
</table>
</div>

<span id="page-362"></span>

|**Option**|**Nom**|**Description**||
|---|---|---|---|
|||A<br>Fonctionnement normal|B<br>Panne secteur|
|||C<br>Sauvegarde cinétique|D<br>Réseau rétabli|
|||E<br>Fonctionnement normal :||
|||Marche rampe||

Le niveau CC pendant [4] Sauvegarde cinétique est égal au paramètre 14-11 Tension secteur à la panne secteur x 1,35. Si le réseau n’est pas rétabli, UCC est maintenue aussi longtemps que possible par une décélération jusqu’à 0 tr/min. Enfin, le variateur passe en roue libre. Si le réseau est rétabli en mode de sauvegarde cinétique, UCC augmente au-dessus du paramètre 14-11 Tension secteur à la panne secteur x 1,35. Ceci se détecte de l’une des façons suivantes :

- Si UCC > paramètre 14-11 Tension secteur à la panne secteur x 1,35 x 1,05.

- Si la vitesse est supérieure à la référence. Ceci est pertinent si le réseau est rétabli à un niveau inférieur au précédent, p. ex. paramètre 14-11 Tension secteur à la panne secteur x 1,35 x 1,02. Cela ne remplit pas le critère du point 1 et le variateur essaie de réduire UCC au paramètre 14-11 Tension secteur à la panne secteur x 1,35 en augmentant la vitesse. Ce n’est pas possible car le réseau ne peut pas être abaissé.

- Vérifier si le moteur fonctionne en mode moteur. Le même mécanisme qu’au point 2 s’applique, mais l’inertie empêche la vitesse de dépasser la vitesse de référence. Cela fait passer le moteur en mode moteur jusqu’à ce que la vitesse dépasse la vitesse de référence et la situation exposée dans le point 2 se produise. Au lieu d’attendre ce critère, le point 3 est introduit.

[5]

Sauv. cinétiq&alarm

La différence entre la sauvegarde cinétique avec ou sans arrêt est que la dernière comporte toujours une décélération jusqu’à 0 tr/min, indépendamment du rétablissement de l’alimentation réseau. La fonction ne détecte pas le rétablissement du réseau. C’est pourquoi le niveau sur le bus CC est relativement élevé pendant la rampe de décélération.

![](../_img/p0362-09.png){width=696px}

*Illustration 69: Sauv. cinéti q &alarm*

<span id="page-363"></span>

|**Option**|**Nom**|**Description**||
|---|---|---|---|
|||A<br>Fonctionnement normal|B<br>Panne secteur|
|||C<br>Sauvegarde cinétique|D<br>Arrêt|
|[6]|Alarme|||
|[7]|Kin. back-up, trip w recovery|Cette option est valide uniquement pour VVC+. La s||

Cette option est valide uniquement pour VVC+. La sauvegarde cinétique avec récupération combine les fonctions de sauvegarde cinétique et de sauvegarde cinétique avec arrêt. Elle permet de sélectionner l’une ou l’autre, selon la vitesse de récupération définie au paramètre 14-15 Kin. Back-up Trip Recovery Level. Si le réseau n’est pas rétabli, le variateur décélère jusqu’à 0 tr/min et s’arrête. Si le réseau est rétabli alors que la sauvegarde cinétique est en cours à une vitesse supérieure à la valeur du paramètre 14-15 Kin. Back-up Trip Recovery Level, le fonctionnement normal reprend. Cela équivaut à [4] Sauvegarde cinétique. Le niveau CC pendant _[7] Kin. back-up, trip w recovery_ est le paramètre 14-11 Tension secteur à la panne secteur x 1,35.

![](../_img/p0363-03.png){width=332px}

**Illustration 70: Sauvegarde cinétique, arrêt avec récupération, réseau rétabli au-dessus du** paramètre 14-15 Kin. Back-up Trip Recovery Level

- A Fonctionnement normal B Panne secteur C Sauvegarde cinétique D Réseau rétabli E Fonctionnement normal : Marche rampe

Si le réseau est rétabli alors que la sauvegarde cinétique est à une vitesse inférieure au paramètre 14-15 Kin. Back-up Trip Recovery Level, le variateur décélère jusqu’à 0 tr/min en utilisant la rampe, puis s’arrête. Si la rampe est plus lente que la rampe de décélération du système, la décélération se fait en mode moteur et UCC est à son niveau normal (UCC,m x 1,35).

<span id="page-364"></span>

**Option**

##### Nom

![](../_img/p0364-03.png){width=362px}

**Illustration 71: Sauvegarde cinétique, arrêt avec récupération, rampe lente, réseau rétabli au-dessous du** paramètre 14-15 Kin. Back-up Trip Recovery Level

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>A</td><td>Fonctionnement normal</td><td>B</td><td>Panne secteur</td></tr>
<tr><td>C</td><td>Sauvegarde cinétique</td><td>D</td><td>Réseau rétabli</td></tr>
<tr><td>E</td><td>Sauvegarde cinétique, décélération jusqu’à l’arrêt</td><td>F</td><td>Arrêt</td></tr>
</table>
</div>

Si la rampe est plus rapide que la rampe de décélération de l’application, la décélération génère du courant. Cela entraîne une UCC plus élevée, qui peut être limitée par le hacheur de freinage/ frein de résistance.

![](../_img/p0364-07.png){width=332px}

**Illustration 72: Sauvegarde cinétique, arrêt avec récupération, rampe rapide, réseau rétabli au-dessous du** paramètre 14-15 Kin. Back-up Trip Recovery Level

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>A</td><td>Fonctionnement normal</td><td>B</td><td>Panne secteur</td></tr>
<tr><td>C</td><td>Sauvegarde cinétique</td><td>D</td><td>Réseau rétabli</td></tr>
<tr><td>E</td><td>Sauvegarde cinétique, décélération jusqu’à l’arrêt</td><td>F</td><td>Arrêt</td></tr>
</table>
</div>

[9]

Kinetic back-up, coast

L’objectif de cette fonction est d’éviter les arrêts dus à un défaut réseau ( _Alarme 36_ ), par exemple lorsque le réseau est faible ou peut être perturbé par le démarrage direct d’autres moteurs. Lorsque le variateur détecte un défaut réseau, il décélère le

![](../_img/p0364-13.png){width=701px}

<span id="page-365"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td></td><td></td><td>moteur à l’aide de la sauvegarde cinétique et le fait tourner en roue libre. Le variateur reste en roue libre pendant le temps défini au paramètre 40-14 Mains Loss Duration - la rampe de décélération réelle en ko. Si le réseau est rétabli après ce délai, le variateur accélère à nouveau. Lorsque le paramètre 40-14 Mains Loss Duration = 60, le variateur redémarre immédiatement la rampe d’accélération si la commande de démarrage du PLC est toujours valide et que la tension réseau est rétablie. Lorsque<br>le paramètre 40-14 Mains Loss Duration = &lt; 60, le variateur attend l’expiration de la temporisation du paramètre 40-14 Mains Loss Duration avant de redémarrer la rampe d’accélération.<br>Cette temporisation empêche un redémarrage involontaire si<br>le variateur détecte que le réseau est de nouveau à un niveau acceptable, mais qu’il n’est pas constamment rétabli.</td></tr>
</table>
</div>

14-11 Tension secteur à la panne secteur

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Type de défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 140 à 600 V</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre définit la tension seuil à laquelle la fonction au paramètre 14-10 Panne secteur est activée. Sélectionner le niveau de détection en fonction de la qualité de l’alimentation. Pour une alimentation de 380 V, régler le paramètre 14-11 Tension secteur à la panne secteur sur 342 V. Il en résulte un niveau de détection CC de 462 V ( paramètre 14-11 Tension secteur à la panne secteur x 1,35).

#### 14-12 Fonct.sur désiqui.réseau

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Trip Lock</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

S’assurer que le réglage du paramètre 0-03 Réglages régionaux correspond au réseau actuel.

Un fonctionnement dans des conditions de déséquilibre important réduit la durée de vie du moteur. Les conditions sont considérées comme sévères si le moteur fonctionne en continu à hauteur de la charge nominale (par exemple, une pompe ou un ventilateur fonctionnant presque à vitesse maximum). Sélectionner le niveau de fonctionnement en cas de déséquilibre réseau. Les options [5] Fast trip lock à [7] Fast warning sont basées sur un principe qui garantit la détection d’une absence de phase réseau en 2 s et réagit en fonction de la sélection. Voir le paramètre 14-17 Fast Mains Phase Loss et le paramètre 14-18 Fast Mains Phase Loss Min Power. Une charge minimale sur le variateur de 2 % de la puissance nominale est requise pour détecter l’absence de phase réseau.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Trip Lock</td><td>Une alarme verrouillée se déclenche en cas de déséquilibre de phase réseau.</td></tr>
<tr><td>[1]</td><td>Avertissement</td><td>Un avertissement est émis en cas de déséquilibre de phase réseau.</td></tr>
</table>
</div>

![](../_img/p0365-11.png){width=720px}

<span id="page-366"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[2]</td><td>Désactivé</td><td>La détection de défaut réseau est désactivée.</td></tr>
<tr><td>[3]</td><td>Déclasser</td><td>Le variateur se déclasse en cas de déséquilibre de phase réseau.</td></tr>
<tr><td>[4]</td><td>Arrêt</td><td>Le variateur s’arrête.</td></tr>
<tr><td>[5]</td><td>Fast Trip Lock</td><td>Une alarme verrouillée se produit en l’absence d’une phase d’entrée réseau.</td></tr>
<tr><td>[6]</td><td>Fast Trip</td><td>Le variateur s’arrête en l’absence d’une phase d’entrée réseau.</td></tr>
<tr><td>[7]</td><td>Fast Warning</td><td>Un avertissement se produit en l’absence d’une phase d’entrée réseau.</td></tr>
</table>
</div>

#### 14-14 Kin. Back-up Time-up

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>60 s</td><td>Type de paramètre :</td><td>Plage, 0 à 60 s</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre définit la temporisation de sauvegarde cinétique en mode flux en cas de fonctionnement sur un réseau basse tension. Si la tension d’alimentation ne dépasse pas la valeur définie au paramètre 14-11 Tension secteur à la panne secteur +5 % dans le temps spécifié, le variateur exécute automatiquement un profil de rampe de décélération contrôlée avant l’arrêt.

#### 14-15 Kin. Back-up Trip Recovery Level

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 60000,000 Reference-FeedbackUnit</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre spécifie le niveau de récupération après sauvegarde cinétique et arrêt. L’unité est définie au paramètre 0-02 Unité vit. mot.

#### 14-16 Kin. Back-up Gain

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>100 %</td><td>Type de paramètre :</td><td>Plage, 0 à 500 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la valeur de gain de sauvegarde cinétique en pourcentage.

#### 14-17 Fast Mains Phase Loss Level

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>100 %</td><td>Type de paramètre :</td><td>Plage, 0 à 500 %</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<span id="page-367"></span>

Régler le niveau auquel les fonctions Fast Mains Phase Loss Trip ou Fast Mains Phase Loss Warning (voir le paramètre 14-12 Fonct.sur désiqui.réseau) doivent être activées.

**REMARQUE**

Un niveau inférieur à la valeur par défaut peut entraîner de fausses alarmes, car cela augmente la sensibilité.

#### 14-18 Fast Mains Phase Loss Min Power

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>2 %</td><td>Type de paramètre :</td><td>Plage, 0 à 100 %</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Régler le niveau de puissance minimum (en % de la puissance nominale) auquel les fonctions Fast Mains Phase Loss Trip ou Fast Mains Phase Loss Warning (voir le paramètre 14-12 Fonct.sur désiqui.réseau) doivent être activées.

**REMARQUE**

Un niveau de puissance minimum de 2 % est une condition préalable au fonctionnement de la fonction Fast Mains Phase Loss.

## 6.16.3 14-2* Trip Reset

Ce groupe de paramètres contient des paramètres pour configurer la gestion du reset automatique et de l’arrêt (trip) spécial et le test automatique ou d’initialisation de la carte de commande.

#### 14-20 Mode reset

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>–</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner le mode de reset après un arrêt. Il est possible de redémarrer le var. après un reset.

**REMARQUE**

Le moteur est susceptible de démarrer sans préavis. Si le nombre spécifié de resets automatiques est atteint dans les 10 minutes, le variateur passe en mode [0] Reset manuel. Une fois le reset manuel effectué, le réglage du paramètre 14-20 Mode reset revient à la sélection initiale. Si le nombre de resets automatiques n’est pas atteint dans les 10 minutes, ou si un reset manuel est effectué, le compteur interne de resets automatiques est remis à zéro.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Reset manuel</td><td>Sélectionner [0] Reset manuel pour effectuer une réinitialisation au moyen de la touche [Reset] ou des entrées digitales.</td></tr>
<tr><td>[1]</td><td>Reset auto. x 1</td><td>Sélectionner [1] à [12] Reset auto. x 1...x 20 pour effectuer entre un et vingt resets automatiques après un arrêt.</td></tr>
<tr><td>[2]</td><td>Reset auto. x 2</td><td></td></tr>
<tr><td>[3]</td><td>Reset auto. x 3</td><td></td></tr>
<tr><td>[4]</td><td>Reset auto. x 4</td><td></td></tr>
</table>
</div>

![](../_img/p0367-17.png){width=720px}

<span id="page-368"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[5]</td><td>Reset auto. x 5</td><td></td></tr>
<tr><td>[6]</td><td>Reset auto. x 6</td><td></td></tr>
<tr><td>[7]</td><td>Reset auto. x 7</td><td></td></tr>
<tr><td>[8]</td><td>Reset auto. x 8</td><td></td></tr>
<tr><td>[9]</td><td>Reset auto. x 9</td><td></td></tr>
<tr><td>[10]</td><td>Reset auto. x 10</td><td></td></tr>
<tr><td>[11]</td><td>Reset auto. x 15</td><td></td></tr>
<tr><td>[12]</td><td>Reset auto. x 20</td><td></td></tr>
<tr><td>[13]</td><td>Reset auto. infini</td><td>Sélectionner cette option pour une réinitialisation en continu après un arrêt.</td></tr>
</table>
</div>

#### 14-21 Temps reset auto.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>10 s</td><td>Type de paramètre :</td><td>Plage, 0 à 600 s</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir l’intervalle de temps entre l’arrêt et le démarrage du mode de reset automatique. Ce paramètre est actif lorsque le paramètre 14-20 Mode reset est réglé sur [1] à [13] Reset auto.

#### 14-22 Mod. exploitation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Fonctionnement normal</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Utiliser ce paramètre pour spécifier le fonctionnement normal, effectuer des tests ou initialiser tous les paramètres sauf le paramètre 15-03 Mise sous tension, le paramètre 15-04 Surtemp. et le paramètre 15-05 Surtension. Cette fonction est active uniquement lorsqu’un cycle de puissance est effectué sur le variateur. Sélectionner [0] Fonction. normal pour le fonctionnement normal du variateur avec le moteur dans l’application choisie. Sélectionner [1] Test carte contrôle pour tester les entrées et les sorties analogiques et digitales ainsi que la tension de commande de +10 V. Cet essai nécessite le raccordement d’un connecteur d’essai avec des liaisons internes. Suivre la procédure ci-dessous pour effectuer le test de la carte de commande :

- Sélectionner [1] Test carte contrôle.

- Mettre hors tension l’alimentation réseau et attendre que le voyant sur l’écran s’éteigne.

- Régler les commutateurs S201 (A53) et S202 (A54) sur ON/I.

- Enficher le connecteur de test.

- Connecter à l’alimentation réseau.

- Effectuer différents essais.

- Les résultats s’affichent sur le LCP et le variateur entre dans une boucle infinie.

- Le paramètre 14-22 Mod. exploitation est réglé automatiquement sur fonctionnement normal. Exécuter un cycle de puissance pour lancer une exploitation normale après un essai de la carte de commande.

<span id="page-369"></span>

##### Si le test est réussi

Le LCP affiche : Carte commande OK.

Couper l’alimentation réseau du variateur et enlever le connecteur d’essai. Le voyant vert de la carte de commande s’allume.

Si le test échoue

Le LCP affiche : Échec E/S de la carte de commande. Remplacer le variateur ou la carte de commande. Le voyant rouge de la carte de commande s’allume. Tester les fiches (relier les bornes suivantes entre elles) : 18-27-32 ; 19-29-33 ; 42-53-54.

**Illustration 73: Test des fiches**

![](../_img/p0369-07.png){width=696px}

Sélectionner [2] Restaura° régl.usine pour remettre toutes les valeurs des paramètres aux réglages par défaut, sauf pour : Paramètre 15-03 Mise sous tension, paramètre 15-04 Surtemp. et paramètre 15-05 Surtension. Le variateur se réinitialise à la prochaine mise sous tension. Le paramètre 14-22 Mod. exploitation revient également au réglage par défaut [0] Fonction. normal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Fonctionnement normal</td><td>Fonctionnement normal du variateur avec le moteur dans l’application choisie.</td></tr>
<tr><td>[1]</td><td>Test carte de commande</td><td>Ne pas oublier de régler les commutateurs S201 (A53) et S202 (A54) comme spécifié dans la description du paramètre lors de la réalisation du test de la carte de commande. Sinon, le test échoue.</td></tr>
<tr><td>[2]</td><td>Restaura° régl.usine</td><td>Sélectionner cette option pour procéder à l’initialisation. Le variateur se réinitialise à la prochaine mise sous tension. Cette option n’efface pas les journaux d’entretien.</td></tr>
<tr><td>[3]</td><td>Mode boot</td><td></td></tr>
<tr><td>[4]</td><td>Initialize all parameters</td><td>Sélectionner cette option pour réinitialiser tous les paramètres (dont ceux du bus et du moteur) aux valeurs par défaut.</td></tr>
<tr><td>[5]</td><td>Clear service logs</td><td><strong>REMARQUE</strong><br>Enregistrer les informations des journaux à l’aide du logiciel de programmation MCT 10 avant d’effacer les journaux d’entretien.<br>Sélectionner cette option et lancer un cycle de puissance pour effacer le journal.</td></tr>
<tr><td>[6]</td><td>Clear param. log</td><td></td></tr>
</table>
</div>

[6] Clear param. log

![](../_img/p0369-11.png){width=720px}

<span id="page-370"></span>

#### 14-24 Délais Al./Limit.C

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>60 s</td><td>Type de paramètre :</td><td>Plage, 0 à 60 s</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir le retard d'arrêt de la limite de courant en s. Un avertissement se déclenche lorsque le courant de sortie atteint la limite de courant (paramètre 4-18 Limite courant). Si l’avertissement de limite de courant est présent en permanence pour la période spécifiée dans ce paramètre, le variateur s’arrête. Pour que le variateur fonctionne en permanence dans la limite de courant sans s’arrêter, régler le paramètre sur 60 s. La surveillance thermique du variateur reste active.

#### 14-25 Délais Al./C.limit ￿

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>60 s</td><td>Type de paramètre :</td><td>Plage, 0 à 60 s</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir le retard d’arrêt de la limite de couple en s. Lorsque le couple de sortie atteint les limites de couple (paramètre 4-16 Mode moteur limite couple et paramètre 4-17 Mode générateur limite couple), un avertissement est déclenché. Si l’avertissement de limite de couple a été présent en permanence pendant la période spécifiée dans ce paramètre, le variateur s’arrête. Désactiver le retard d’arrêt en réglant le paramètre sur 60 s. La surveillance thermique du variateur reste active.

#### 14-26 Temps en U limit.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 35 s</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Un arrêt se produit à l’expiration du temps indiqué si le variateur détecte une surtension durant le laps de temps défini. Si la valeur est 0, le mode de protection est désactivé.

## 6.16.4 14-3* Ctrl I lim. courant

Le variateur est équipé d’un contrôleur de limite de courant intégré qui est activé lorsque le courant du moteur, et donc le couple, est supérieur aux limites de couple définies dans les paramètres 4-16 Mode moteur limite couple et 4-17 Mode générateur limite couple. Si la limite de courant est atteinte en mode moteur ou en mode régénérateur, le variateur tente de réduire le couple le plus rapidement possible en dessous des limites de couple prédéfinies sans perdre le contrôle du moteur. Pendant que le contrôle de courant est actif, le variateur peut être arrêté uniquement à l’aide d’une entrée digitale réglée sur [2] Lâchage ou [3] Roue libre NF. D’autres signaux sur les bornes 18 à 33 sont inactifs tant que le variateur n’est pas sorti de la limite de courant. Si l’on utilise une entrée digitale réglée sur [2] Lâchage ou [3] Roue libre NF, le moteur n’utilise pas la rampe de décélération, puisque le variateur est en roue libre. Si un arrêt rapide est nécessaire, utiliser la fonction de commande de frein mécanique ainsi qu’un frein électromécanique externe installé sur l’application.

#### 14-30 Ctrl.I limite, Gain P

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>100 %</td><td>Type de paramètre :</td><td>Plage, 5 à 500 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
</table>
</div>

<span id="page-371"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Saisir le gain proportionnel du contrôleur de limite de courant. Si une valeur élevée est sélectionnée, le contrôleur réagit plus rapidement. Un réglage trop élevé entraîne une instabilité du contrôleur.

#### 14-31 Ctrl.I limite, tps Intég.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0,002 à 2 s</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Contrôle le temps d’intégration du contrôleur de limite de courant. En lui donnant une valeur plus faible, cela le fait réagir plus vite. Une valeur trop faible entraîne une instabilité du contrôleur.

#### 14-32 Ctrl.I limite, tps filtre

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 1 à 100 ms</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-4</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Contrôle le filtre passe-bas du contrôleur de limite de courant. Cela permet de réagir aux valeurs de pointe ou aux valeurs moyennes. Lorsque les valeurs moyennes sont sélectionnées, il est parfois possible de fonctionner avec un courant de sortie plus élevé et de déclencher un arrêt lorsque la limite matérielle de courant est atteinte. Cependant, la commande réagit plus lentement car elle ne réagit pas aux valeurs immédiates.

#### 14-35 Protec. anti-immobilisation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[1] Activé</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

**REMARQUE**

Ce paramètre est actif en mode flux uniquement.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Désactivé</td><td>Désactive la protection anti-immobilisation en cas d’affaiblissement de champ en mode flux et peut causer la perte du moteur.</td></tr>
<tr><td>[1]*</td><td>Activé</td><td>Active la protection anti-immobilisation en cas d’affaiblissement de champ en mode flux.</td></tr>
</table>
</div>

## 6.16.5 14-4* Optimisation énerg.

Paramètres d’adaptation du niveau d’optimisation de l’énergie en mode Couple variable (VT) et Optimisation automatique de l’énergie (AEO) au paramètre 1-03 Caract.couple.

<span id="page-372"></span>

#### 14-40 Niveau VT

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>66 %</td><td>Type de paramètre :</td><td>Plage, 40 à 90 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

**REMARQUE**

Ce paramètre ne peut pas être réglé lorsque le moteur est en marche.

**REMARQUE**

Ce paramètre n’est pas actif lorsque le paramètre 1-10 Construction moteur est réglé sur [1] PM, SPM non saillant.

Saisir le niveau de magnétisation du moteur à faible vitesse. La sélection d’une valeur faible réduit les pertes d’énergie dans le moteur, mais également la capacité de charge.

#### 14-41 Magnétisation AEO minimale

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 40 à 200 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Ce paramètre n’est pas actif lorsque le paramètre 1-10 Construction moteur est réglé sur [1] PM, SPM non saillant.

Saisir la magnétisation minimale autorisée pour l’AEO. La sélection d’une valeur faible réduit les pertes d’énergie dans le moteur, mais elle peut également réduire la résistance aux changements soudains de charge.

#### 14-42 Fréquence AEO minimale

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 5 à 255 Hz</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Ce paramètre n’est pas actif lorsque le paramètre 1-10 Construction moteur est réglé sur [1] PM, SPM non saillant.

Saisir la fréquence minimale à laquelle l’optimisation automatique de l’énergie (AEO) s’active.

#### 14-43 Cos phi moteur

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0,40 à 0,95</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

![](../_img/p0372-20.png){width=701px}

<span id="page-373"></span>

La consigne Cos(phi) est automatiquement réglée pour des performances AEO optimales. Normalement, il ne faut pas modifier ce paramètre. Toutefois, dans certaines situations, il peut s’avérer nécessaire de saisir une nouvelle valeur pour assurer un réglage plus précis.

#### 14-44 d-axis Reference Gain

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>100 %</td><td>Type de paramètre :</td><td>Plage, 0 à 200 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Paramètre de réglage du courant de l’axe d. 100 % indique le couple maximal par ampère en fonction des paramètres du moteur.

L’augmentation du couple maximal peut améliorer le facteur de puissance de la machine, ce qui peut augmenter la consommation de courant. Le paramètre de réglage permet de :

- Régler la consommation de courant minimale, en tenant compte des tolérances dans les paramètres du moteur.

- Obtenir l’équilibre optimal entre la consommation de courant et le facteur de puissance de la machine à un point de fonctionnement donné.

#### 14-46 PROFIEnergy Times

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 0x7ffffff, tableau [3]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Paramètre avec un tableau de 3. _[0] Time to pause_ , _[1] Time min stay_ , _[2] Time regular operate_ .

#### 14-47 PROFIEnergy State

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[255] Ready to operate</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1]</td><td>LCP off</td><td></td></tr>
<tr><td>[4]</td><td>Internal fan off</td><td></td></tr>
<tr><td>[7]</td><td>Gatedrive off</td><td></td></tr>
<tr><td>[10]</td><td>Mains off</td><td></td></tr>
<tr><td>[13]</td><td>External fan off</td><td></td></tr>
<tr><td>[255]*</td><td>Ready to operate</td><td></td></tr>
</table>
</div>

#### 14-48 PROFIEnergy Desired State

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[255] Ready to operate</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>–</td></tr>
</table>
</div>

<span id="page-374"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1]</td><td>LCP off</td><td></td></tr>
<tr><td>[4]</td><td>Internal fan off</td><td></td></tr>
<tr><td>[7]</td><td>Gatedrive off</td><td></td></tr>
<tr><td>[10]</td><td>Mains off</td><td></td></tr>
<tr><td>[13]</td><td>External fan off</td><td></td></tr>
<tr><td>[255]*</td><td>Ready to operate</td><td></td></tr>
</table>
</div>

#### 14-49 PROFIEnergy Info

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 0x7ffffff, tableau [115]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Affichage des informations sur PROFIEnergy.

## 6.16.6 14-5* Environnement

#### AMA et filtres moteur

Le tableau suivant détaille les options AMA recommandées lorsque des filtres moteur sont connectés entre le variateur et le moteur. L’AMA est indépendante de la sélection effectuée au paramètre 1-00 Mode Config. et au paramètre 1-01 Principe Contrôle Moteur.

**Tableau 42: Types de filtre moteur**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Construction moteur</strong></th><th colspan="2"><strong>Type de filtre</strong></th></tr>
<tr><td></td><td><strong>MCC 102 dU/dt Filters</strong></td><td><strong>MCC 101 Sine-wave Filters et MCC 201 All-mode Filters</strong></td></tr>
<tr><td></td><td colspan="2"><strong>Options AMA valides P1-29</strong></td></tr>
<tr><td rowspan="3">ASM et SPM</td><td>[1] Complete AMA</td><td>[2] Reduced AMA</td></tr>
<tr><td>[2] Reduced AMA</td><td>[4] Enable reduced AMA II</td></tr>
<tr><td>[4] Enable reduced AMA II</td><td>–</td></tr>
<tr><td rowspan="3">IPM</td><td>[1] Complete AMA</td><td>[2] Reduced AMA</td></tr>
<tr><td>[2] Reduced AMA</td><td>AMA II non disponible</td></tr>
<tr><td>AMA II non disponible</td><td>–</td></tr>
</table>
</div>

**REMARQUE**

Effectuer un cycle de puissance après avoir modifié l’un des paramètres de ce groupe de paramètres.

Utiliser ces paramètres lorsque le variateur fonctionne dans des conditions environnementales spéciales.

<span id="page-375"></span>

#### 14-50 Filtre RFI

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[1] Actif</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Activer ou désactiver le filtre RFI. Le filtre RFI permet au variateur d’être conforme aux normes CEM. Sélectionner [0] Inactif uniquement si le variateur est relié à une source réseau isolée (réseau IT).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Inactif</td><td></td></tr>
<tr><td>[1]*</td><td>Actif</td><td></td></tr>
</table>
</div>

#### 14-51 Compensation CC

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>–</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

La tension CA-CC redressée du bus CC du variateur est associée à des ondulations de tension. L’amplitude de ces ondulations peut augmenter avec la charge. Il faut les éviter car elles peuvent générer des ondulations de courant et de couple. Une méthode de compensation permet de réduire ces ondulations de tension dans le bus CC. En général, la compensation du bus CC est recommandée pour la plupart des applications, mais il faut agir avec précaution en cas d’affaiblissement de champ lors de l’exploitation car cela peut générer des oscillations de vitesse au niveau de l’arbre moteur. En cas d’affaiblissement de champ, désactiver la compensation du bus CC.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Inactif|Désactive la compensation du bus CC.|
|[1]|Actif|Active la compensation du bus CC.|
|[2]|Avancé|Compensation améliorée de l’ondulation du bus CC causée par la<br>fréquence réseau et le déséquilibre de la tension d’alimentation.|

|**REMARQUE**|
|---|
|Leparamètre 0-03 Réglages régionauxdoit être réglé|
|correctement en fonction du réseau actuel.|

#### 14-52 Contrôle ventil

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Auto</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner la vitesse minimale du ventilateur principal.

<span id="page-376"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Auto</td><td>Sélectionner [0] Auto pour que le ventilateur fonctionne uniquement lorsque la température interne du variateur<br>est comprise entre 35 °C (95 °F) et environ 55 °C (131 °F). Le ventilateur fonctionne à une vitesse lente en dessous de 35 °C (95 °F) et à pleine vitesse à environ 55 °C (131 °F).</td></tr>
<tr><td>[1]</td><td>À 50%</td><td>Le ventilateur fonctionne toujours à 50 % ou plus de sa vitesse. Le ventilateur fonctionne à 50 % de sa vitesse à 35 °C (95 °F) et à pleine vitesse à environ 55 °C (131 °F).</td></tr>
<tr><td>[2]</td><td>À 75%</td><td>Le ventilateur fonctionne toujours à 75 % ou plus de sa vitesse. Le ventilateur fonctionne à 75 % de sa vitesse à 35 °C (95 °F) et à pleine vitesse à environ 55 °C (131 °F).</td></tr>
<tr><td>[3]</td><td>À 100%</td><td>Le ventilateur fonctionne toujours à 100 % de sa vitesse.</td></tr>
<tr><td>[4]</td><td>Auto (basse temp. env.)</td><td>Cette option est identique à [0] Auto mais avec des considérations spéciales autour et en dessous de 0 °C (32 °F). Avec l’option [0] Auto, il y a un risque que le ventilateur se mette à fonctionner autour de 0 °C car le variateur détecte un défaut du capteur et protège ainsi le variateur tout en signalant l’avertissement 66, Heat sink Temperature Low. L’option [4] Auto (basse temp. env.) peut être utilisée dans des environnements très froids pour prévenir les effets négatifs de ce refroidissement supplémentaire et éviter ainsi l’avertissement 66, Heat sink Temperature Low.</td></tr>
</table>
</div>

#### 14-53 Surveillance ventilateur

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[1] Avertissement</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner l’action du variateur en cas de défaut du ventilateur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Désactivé</td><td></td></tr>
<tr><td>[1]*</td><td>Avertissement</td><td></td></tr>
<tr><td>[2]</td><td>Arrêt</td><td></td></tr>
</table>
</div>

#### 14-55 Filtre de sortie

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Pas de filtre</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

<span id="page-377"></span>

**ATTENTION**

#### SURCHAUFFE DU FILTRE OU DU VARIATEUR DE FRÉQUENCE

Un réglage incorrect du paramètre 14-55 Filtre de sortie peut entraîner une surchauffe, endommager l’équipement et causer des blessures corporelles.

l Toujours régler le paramètre 14-55 Filtre de sortie sur [2] Filtre sinus fixe lorsqu’un filtre sinus est utilisé.

**REMARQUE**

Ce paramètre ne peut pas être réglé lorsque le moteur est en marche.

**REMARQUE**

Réinitialiser le variateur après avoir sélectionné [2] Filtre sinus fixe.

Sélectionner le type de filtre de sortie connecté.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Pas de filtre</td><td>Régler le paramètre lorsque des VLT® MCC 102 dU/dt Filters<br>ou VLT® MCC 105 Common-mode Filters haute fréquence sont raccordés au variateur.</td></tr>
<tr><td>[1]</td><td>Filtre sinus</td><td>Utiliser le réglage à des fins de rétrocompatibilité. Régler le paramètre 14-56 Capacité filtre de sortie et le paramètre 14-57 Inductance filtre de sortie. Le réglage de ce paramètre ne limite pas la plage de la fréquence de commutation.</td></tr>
</table>
</div>

<span id="page-378"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[2]</td><td>Filtre sinus fixe</td><td><strong>REMARQUE</strong><br>RÉGLAGE DU FILTRE SINUS FIXE<br>Garantit que le filtre fonctionne dans la gamme de sécurité des fréquences de commutation.<br>• Utiliser le réglage uniquement pour les VLT® MCC 101 Sine-wave Filters.<br>Lors du réglage de l’option pour les VLT® MCC 101 Sine-wave Filters, le paramètre définit une limite minimale autorisée pour<br>la fréquence de commutation et garantit que le filtre fonctionne dans la plage de sécurité des fréquences de commutation. L’option prend en charge toutes les opérations de principe<br>de contrôle du filtre. Régler le paramètre 14-56 Capacité filtre<br>de sortie et le paramètre 14-57 Inductance filtre de sortie. Le réglage de l’option permet de régler le type de modulation sur la modulation vectorielle asynchrone de flux du stator (SFAVM), ce qui réduit le bruit de commutation acoustique du filtre.</td></tr>
<tr><td>[5]</td><td>All-mode Filter</td><td><strong>REMARQUE</strong><br>FILTRAGE TOUT MODE<br>Assure une condition de fonctionnement de filtre tout<br>mode et garantit que le filtre fonctionne dans la gamme de sécurité des fréquences de commutation.<br>• Utiliser ce réglage uniquement pour les VLT® MCC 201 All-mode Filters.<br>Lors du réglage de l’option pour le VLT® MCC 201 All-mode Filter, le paramètre active les conditions de fonctionnement du filtre tout mode, qui incluent des réglages pour une limite minimale autorisée de la fréquence de commutation et garantissent que<br>le filtre fonctionne dans la plage de sécurité des fréquences de commutation.<br>L’option prend en charge toutes les opérations de principe de contrôle du filtre. Régler le paramètre 14-56 Capacité filtre de sortie et le paramètre 14-57 Inductance filtre de sortie.<br>Le réglage de l’option permet de régler le type de modulation sur la modulation vectorielle asynchrone de flux du stator (SFAVM), ce qui réduit le bruit de commutation acoustique du filtre.</td></tr>
</table>
</div>

#### 14-56 Capacité filtre de sortie

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0,1 à 6500 uF</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-7</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

<span id="page-379"></span>

Régler la valeur Cy (capacité) du filtre de sortie en uF, en cas d’utilisation du VLT® MCC 101 Sine-wave Filter et du VLT® MCC 201 Allmode Filter. Voir la valeur de capacité sur l’étiquette de produit du filtre. La valeur est la capacité raccordée en étoile équivalente du filtre. Lorsque les filtres sont installés en parallèle, saisir la valeur de capacité combinée du filtre en parallèle. La valeur est la capacité équivalente raccordée en étoile (Cy ) du filtre multipliée par le nombre de filtres installés en parallèle.

**REMARQUE**

RÉGLAGE DU VLT® MCC 101 SINE-WAVE FILTER ET DU VLT® MCC 201 ALL-MODE FILTER

Active la compensation précise du flux lorsque l’option [2] Flux ss retour ou [3] Flux w/motor feedback est sélectionnée au paramètre 1-01 Principe Contrôle Moteur.

l Saisir la valeur de capacité correcte du filtre raccordé.

#### 14-57 Inductance filtre de sortie

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0,001 à 65 mH</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-6</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Régler l’inductance du filtre de sortie en mH, en cas d’utilisation du VLT® MCC 101 Sine-wave Filter et du VLT® MCC 201 All-mode Filter. Pour connaître la valeur de l’inductance, voir l’étiquette de produit du filtre. Lorsque des filtres sont installés en parallèle, saisir la valeur d’inductance combinée des filtres installés en parallèle. La valeur d’inductance du paramètre est la valeur d’inductance du filtre divisée par le nombre de filtres en parallèle.

**REMARQUE**

RÉGLAGE DU VLT® MCC 201 ALL-MODE FILTER ET DU VLT® MCC 101 SINE-WAVE FILTER

Active la compensation précise du contrôle de flux lorsque l’option [2] Flux ss retour ou [3] Flux w/motor feedback est sélectionnée au paramètre 1-01 Principe Contrôle Moteur.

l Saisir la valeur d’inductance correcte du filtre raccordé.

#### 14-59 Nombre effectif d’onduleurs

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 1 à 1</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Régler le nombre effectif d’unités de puissance.

## 6.16.7 14-6* Déclasst auto

Ce groupe de paramètres contient des paramètres de déclassement du variateur en cas de température élevée.

#### Aucun arrêt en cas de surcharge de l’onduleur

Sur certains systèmes, le variateur n’a pas été dimensionné de manière à pouvoir produire le courant requis en tous points de la caractéristique opérationnelle de débit maximal. Sur ces points, le moteur nécessite un courant supérieur au courant nominal du variateur. Le variateur est capable de produire 110 % du courant nominal pendant 60 s en continu. S’il présente toujours une surcharge, le variateur s’arrête normalement (entraînant l’arrêt du moteur en roue libre) et émet une alarme.

<span id="page-380"></span>

![](../_img/p0380-01.png){width=682px}

**Illustration 74: Courant de sortie en condition de surcharge**

Si le moteur ne peut pas fonctionner en continu à la capacité demandée, le faire tourner à vitesse réduite pendant un moment.

Sélectionner le paramètre 14-61 Fonct. en surcharge onduleur pour réduire automatiquement la vitesse du moteur jusqu’à ce que le courant de sortie soit inférieur à 100 % du courant nominal (réglé au paramètre 14-62 Cour. déclass.surch.onduleur). Le paramètre 14-61 Fonct. en surcharge onduleur constitue une alternative à l’arrêt du variateur.

Le variateur évalue la charge sur la partie puissance à l’aide d’un compteur de charge d’onduleur, ce qui génère un avertissement à 98 % et une réinitialisation de l’avertissement à 90 %. À 100 %, le variateur s’arrête et émet une alarme. L’état du compteur peut être consulté au paramètre 16-35 Thermique onduleur.

Si le paramètre 14-61 Fonct. en surcharge onduleur est défini sur [3] Déclasser, la vitesse du moteur diminue lorsque le compteur dépasse 98 % et reste réduite jusqu’à ce que le compteur chute en dessous de 90,7 %. Si le paramètre 14-62 Cour. déclass.surch.onduleur est configuré sur 95 % par exemple, une surcharge permanente occasionne des variations de vitesse sur la pompe entre des valeurs correspondant à 110 % et 95 % du courant nominal de sortie du variateur.

#### 14-60 Fonction en surtempérature

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Arrêt</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Si la température du radiateur ou de la carte de commande dépasse une limite programmée en usine, un avertissement est activé. Si la température continue à augmenter, sélectionner la réaction du variateur : arrêt (alarme verrouillée) ou déclassement du courant de sortie.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Arrêt</td><td>Le variateur s’arrête (alarme verrouillée) et génère une alarme. Effectuer un cycle de puissance pour réinitialiser l’alarme. Le moteur ne redémarre pas tant que la température du radiateur reste supérieure à la limite de l’alarme.</td></tr>
<tr><td>[1]</td><td>Déclasser</td><td>En cas de dépassement de la température critique, le courant de sortie est réduit jusqu’à l’obtention de la température admissible.</td></tr>
</table>
</div>

<span id="page-381"></span>

#### 14-61 Fonct. en surcharge onduleur

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Arrêt</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

À utiliser en cas de surcharge permanente au-delà des limites thermiques (110 % pendant 60 s).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Arrêt</td><td>Sélectionner [0] Arrêt pour arrêter le variateur et émettre une alarme.</td></tr>
<tr><td>[1]</td><td>Déclasser</td><td>Réduit la vitesse du moteur et diminue la charge sur la section de puissance, afin de la laisser refroidir.</td></tr>
</table>
</div>

#### 14-62 Cour. déclass.surch.onduleur

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>95 %</td><td>Type de paramètre :</td><td>Plage, 50 à 100 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir le niveau de courant (en % du courant de sortie nominal du variateur) lors d’un fonctionnement avec une vitesse du moteur réduite après une surcharge du variateur (110 % pendant 60 s).

## 6.16.8 14-8* Options

14-80 Option alimentée par 24 V CC externe

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[1] Oui</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

**REMARQUE**

Pour activer la modification de paramètre, effectuer un cycle de puissance.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Non</td><td>Sélectionner cette option pour utiliser l’alimentation 24 V CC du variateur.</td></tr>
<tr><td>[1]*</td><td>Oui</td><td>Sélectionner cette option si une alimentation externe 24 V<br>CC alimente l’option. Les entrées et sorties sont isolées galvaniquement du variateur lorsqu’elles sont alimentées par une source externe.</td></tr>
</table>
</div>

14-88 Option Data Storage

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 65535, tableau [24]</td></tr>
</table>
</div>

<span id="page-382"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre sauvegarde les informations sur les options après un cycle de puissance.

#### 14-89 Option Detection

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Protect option config.</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionne le comportement du variateur lorsqu’un changement de configuration d’une option est détecté.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Protect option config.</td><td>Gèle les réglages actuels et empêche les changements indésirables lorsqu’une option manquante ou défectueuse est détectée.</td></tr>
<tr><td>[1]</td><td>Enable option change</td><td>Modifie les réglages du variateur et est utilisé lors d’une modification de la configuration du système. Le réglage de<br>ce paramètre revient à [0] Protect option config. après une modification d’option.</td></tr>
</table>
</div>

## 6.16.9 14-9* Régl. panne

#### 14-90 Niveau panne

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>–</td><td>Type de paramètre :</td><td>Option, tableau [28]</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Il s’agit d‘un paramètre de tableau composé de 26 éléments. Chacun des bits peut être réglé sur l’une des options suivantes. Utiliser ce paramètre pour personnaliser les niveaux de panne.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Inactif</td><td>Utiliser [0] Inactif avec prudence, car ce réglage ignore tous les avertissement et toutes les alarmes de la source choisie.</td></tr>
<tr><td>[1]</td><td>Avertissement</td><td></td></tr>
<tr><td>[2]</td><td>Arrêt</td><td>Changer un niveau de panne de l’option par défaut [3] Alarme verr. à l’option [2] Alarme entraîne le reset automatique de l’alarme. Pour les alarmes impliquant un surcourant, le variateur dispose d’une protection matérielle qui génère une récupération de 3 minutes après deux incidents de surcourant consécutifs. Cette protection matérielle ne peut pas être désactivée.</td></tr>
</table>
</div>

<span id="page-383"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[3]</td><td>Alarme verr.</td><td></td></tr>
<tr><td>[4]</td><td>Arrêt &amp; reset retardé</td><td>Cette option ajoute un délai entre les resets automatiques, elle est sinon identique à l’option [2] Alarme. Le délai évite les tentatives répétées de reset en cas de surcourant. La protection matérielle du variateur impose un temps de récupération de 3 minutes après deux surcourants consécutifs (sur un court intervalle).</td></tr>
</table>
</div>

**Tableau 43: Actions possibles lorsque l’alarme sélectionnée apparaît**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Panne</strong></th><th><strong>Paramètre</strong></th><th><strong>Alarme</strong></th><th><strong>Inactif</strong></th><th><strong>Avertissement</strong></th><th><strong>Arrêt</strong></th><th><strong>Alarme verr.</strong></th><th><strong>Arrêt &amp; reset retardé</strong></th></tr>
<tr><td>10 V bas</td><td>1490.0</td><td>1</td><td>X<sup>(1)</sup></td><td>D<sup>(2)</sup></td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>24 V bas</td><td>1490.1</td><td>47</td><td>X</td><td>–</td><td>–</td><td>D</td><td>–</td></tr>
<tr><td>1,8 V bas</td><td>1490.2</td><td>48</td><td>X</td><td>–</td><td>–</td><td>D</td><td>–</td></tr>
<tr><td>Limite tension</td><td>1490.3</td><td>64</td><td>X</td><td>D</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>Défaut terre pendant rampe</td><td>1490.4</td><td>14</td><td>–</td><td>–</td><td>D</td><td>X</td><td>–</td></tr>
<tr><td>Défaut terre 2 en fonctionne-ment continu</td><td>1490.5</td><td>45</td><td>–</td><td>–</td><td>D</td><td>X</td><td>–</td></tr>
<tr><td>Limite couple</td><td>1490.6</td><td>12</td><td>X</td><td>D</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>Surcourant</td><td>1490.7</td><td>13</td><td>–</td><td>–</td><td>–</td><td>D</td><td>X</td></tr>
<tr><td>Court-circuit</td><td>1490.8</td><td>16</td><td>–</td><td>–</td><td>X</td><td>D</td><td>–</td></tr>
<tr><td>Tempér. radia-teur</td><td>1490.9</td><td>29</td><td>–</td><td>–</td><td>X</td><td>D</td><td>–</td></tr>
<tr><td>Capteur radiat</td><td>1490.10</td><td>39</td><td>–</td><td>–</td><td>X</td><td>D</td><td>–</td></tr>
<tr><td>Temp. carte ctrl.</td><td>1490.11</td><td>65</td><td>–</td><td>–</td><td>X</td><td>D</td><td>–</td></tr>
<tr><td>T° carte puis.</td><td>1490.12</td><td>69</td><td>–</td><td>(3)</td><td>X</td><td>D</td><td>–</td></tr>
<tr><td>Température du radiateur<sup>(4)(4)</sup></td><td>1490.13</td><td>244</td><td>–</td><td>–</td><td>X</td><td>D</td><td>–</td></tr>
<tr><td>Capteur radiatr<sup>(4)</sup></td><td>1490.14</td><td>245</td><td>–</td><td>–</td><td>X</td><td>D</td><td>–</td></tr>
<tr><td>T° carte puis.<sup>(4)</sup></td><td>1490.15</td><td>247</td><td>–</td><td>–</td><td>X</td><td>D</td><td>–</td></tr>
<tr><td>Phase U abs.</td><td>1490.16</td><td>30</td><td>–</td><td>–</td><td>X</td><td>D</td><td>–</td></tr>
<tr><td>Phase V abs.</td><td>1490.16</td><td>31</td><td>–</td><td>–</td><td>X</td><td>D</td><td>–</td></tr>
<tr><td>Phase W abs.</td><td>1490.16</td><td>32</td><td>–</td><td>–</td><td>X</td><td>D</td><td>–</td></tr>
<tr><td>Erreur de li-mite de décol-matage</td><td>1490.17</td><td>100</td><td>–</td><td>–</td><td>–</td><td>D</td><td>–</td></tr>
<tr><td>Surcharge on-duleur</td><td>1490.18</td><td>9</td><td>–</td><td>–</td><td>–</td><td>D</td><td>–</td></tr>
</table>
</div>

<span id="page-384"></span>

**Tableau 43: Actions possibles lorsque l’alarme sélectionnée apparaît -** (suite)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Panne</strong></th><th><strong>Paramètre</strong></th><th><strong>Alarme</strong></th><th><strong>Inactif</strong></th><th><strong>Avertissement</strong></th><th><strong>Arrêt</strong></th><th><strong>Alarme verr.</strong></th><th><strong>Arrêt &amp; reset retardé</strong></th></tr>
<tr><td>Limite de cou-rant<sup>(5)</sup></td><td>1490.19</td><td>59</td><td>X</td><td>D</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>Rotor verrouill</td><td>1490.20</td><td>99</td><td>–</td><td>–</td><td>D</td><td>X</td><td>–</td></tr>
<tr><td>Défaut terre AIC</td><td>1490.21</td><td>407</td><td>X</td><td>X</td><td>X</td><td>D</td><td>X</td></tr>
<tr><td>Tension du bus CC hors plage</td><td>1490.22</td><td>404</td><td>X</td><td>X</td><td>X</td><td>D</td><td>X</td></tr>
<tr><td>Déf. contac-teur sect.</td><td>1490.23</td><td>300</td><td>X</td><td>X</td><td>X</td><td>D</td><td>X</td></tr>
<tr><td>Inutilisé</td><td>1490.24</td><td>x</td><td>X</td><td>X</td><td>X</td><td>D</td><td>X</td></tr>
<tr><td>Contacteur ventilateur</td><td>1490.25</td><td>431</td><td>–</td><td>–</td><td>X</td><td>D</td><td>–</td></tr>
<tr><td>Erreur charge</td><td>1490.26</td><td>33</td><td>X</td><td>X</td><td>X</td><td>D</td><td>X</td></tr>
<tr><td>Défaut com.bus</td><td>1490.27</td><td>34</td><td>X</td><td>D</td><td>–</td><td>–</td><td>–</td></tr>
</table>
</div>

_1) X = sélection possible_

_2) D = valeur par défaut_

_3) Sur les variateurs petits et moyens, l’alarme 69, T° carte puis. n’est qu’un avertissement._

_4) Variateurs haute puissance uniquement._

_5) L’avertissement 59 est configuré dans 1490.19. L’avertissement de limite de courant peut être affiché au choix. Impossible de configurer l’alarme._

Le VLT® Motion Control Tool MCT 10 comporte les numéros d’élément répertoriés dans la colonne ID. Utiliser ce tableau avec le MCT 10 pour obtenir des informations sur les niveaux de défaut spécifiques.
